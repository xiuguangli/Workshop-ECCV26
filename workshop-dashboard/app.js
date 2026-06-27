const bundle = window.ECCV_WORKSHOP_DASHBOARD_DATA;

const state = {
  data: bundle?.data ?? null,
  category: "all",
  filter: "all",
  sort: "id",
  query: "",
};

const els = {
  lastVerified: document.querySelector("#lastVerified"),
  totalCount: document.querySelector("#totalCount"),
  challengeCount: document.querySelector("#challengeCount"),
  deadlineCount: document.querySelector("#deadlineCount"),
  enrichedCount: document.querySelector("#enrichedCount"),
  categoryCount: document.querySelector("#categoryCount"),
  searchInput: document.querySelector("#searchInput"),
  sortSelect: document.querySelector("#sortSelect"),
  filters: [...document.querySelectorAll(".filter")],
  categoryRail: document.querySelector("#categoryRail"),
  workshopGrid: document.querySelector("#workshopGrid"),
  resultTitle: document.querySelector("#resultTitle"),
  resultMeta: document.querySelector("#resultMeta"),
  emptyState: document.querySelector("#emptyState"),
  resetCategory: document.querySelector("#resetCategory"),
  categoryTemplate: document.querySelector("#categoryTemplate"),
  workshopTemplate: document.querySelector("#workshopTemplate"),
};

function formatDate(value) {
  if (!value) return "未公开";
  return value;
}

function formatDuration(value) {
  switch (value) {
    case "full-day":
      return "全天";
    case "half-day":
      return "半天";
    default:
      return value || "未公开";
  }
}

function humanStatus(workshop) {
  if (isChallenge(workshop)) return "Challenge";
  if (hasKeynote(workshop)) return "Keynote";
  if (workshop.status === "enriched") return "Enriched";
  if (workshop.status === "partially_enriched") return "Partial";
  return workshop.status || "Unknown";
}

function isChallenge(workshop) {
  return workshop.activities?.has_challenge === true || (workshop.research?.challenges || []).length > 0;
}

function hasKeynote(workshop) {
  return workshop.activities?.has_keynote === true || (workshop.research?.keynotes || []).length > 0;
}

function hasDeadline(workshop) {
  return Boolean(workshop.important_dates?.submission_deadline || workshop.research?.important_dates?.submission_deadline);
}

function localFileHref(path) {
  return `../${path}`;
}

function getWorkshops() {
  return state.data?.workshops || [];
}

function getResearch(workshop) {
  return workshop.research || {};
}

function getMetadata(workshop) {
  return workshop.metadata || {};
}

function summarizePeople(items, fallback, limit = 2) {
  if (items.length) {
    const visible = items.slice(0, limit).map((item) => {
      const name = item.name || item.speaker_name || item.challenge_name || "Unknown";
      const affiliation = item.affiliation || "";
      const text = [name, affiliation].filter(Boolean).join(" · ");
      return item.email ? `${text} (${item.email})` : text;
    });
    if (items.length > limit) visible.push(`+${items.length - limit}`);
    return visible.join(" / ");
  }
  return fallback || "未公开";
}

function summarizeKeynotes(workshop) {
  const keynotes = getResearch(workshop).keynotes || [];
  if (!keynotes.length) return "暂无公开 keynote";
  return summarizePeople(keynotes, "暂无公开 keynote");
}

function summarizeChallenges(workshop) {
  const research = getResearch(workshop);
  const details = research.challenge_details || [];
  const names = [];

  details.forEach((item) => {
    const head = item.challenge_name || item.platform || "";
    const deadline = item.submission_deadline ? ` · ${formatDate(item.submission_deadline)}` : "";
    const text = `${head}${deadline}`.trim();
    if (text) names.push(text);
  });

  if (!names.length) {
    (research.challenges || []).forEach((challenge) => {
      if (challenge) names.push(String(challenge));
    });
  }

  if (!names.length) return "暂无公开 challenge";
  if (names.length > 2) return `${names.slice(0, 2).join(" / ")} / +${names.length - 2}`;
  return names.join(" / ");
}

function summarizePapers(workshop) {
  const research = getResearch(workshop);
  const papers = research.papers || getMetadata(workshop).papers || [];
  if (!papers.length) return "暂无代表论文";
  const first = papers[0];
  const countLabel = `${papers.length} paper${papers.length > 1 ? "s" : ""}`;
  const title = first.title || first.paper_id || "Unnamed paper";
  const date = first.publish_date ? ` · ${first.publish_date}` : "";
  const extra = papers.length > 1 ? ` · +${papers.length - 1}` : "";
  return `${countLabel} · ${title}${date}${extra}`;
}

function summarizeOrganizers(workshop) {
  const research = getResearch(workshop);
  const metadata = getMetadata(workshop);
  const organizers = research.organizers || metadata.organizers || [];
  if (organizers.length) {
    return summarizePeople(organizers, workshop.main_organizer || metadata.main_organizer || "未公开");
  }
  return [workshop.main_organizer, workshop.main_contact_email].filter(Boolean).join(" · ") || "未公开";
}

function summarizeLocation(workshop) {
  const research = getResearch(workshop);
  const metadata = getMetadata(workshop);
  return research.location || metadata.location || "Malmö, Sweden";
}

function summarizeDeadline(workshop) {
  const research = getResearch(workshop);
  const importantDates = workshop.important_dates || research.important_dates || getMetadata(workshop).important_dates || {};
  const parts = [];

  if (importantDates.submission_deadline) {
    parts.push(`Submission ${formatDate(importantDates.submission_deadline)}`);
  }
  if (importantDates.notification_date) {
    parts.push(`Notification ${formatDate(importantDates.notification_date)}`);
  }
  if (importantDates.camera_ready) {
    parts.push(`Camera-ready ${formatDate(importantDates.camera_ready)}`);
  }
  if (importantDates.workshop_date) {
    parts.push(`Workshop ${formatDate(importantDates.workshop_date)}`);
  }

  if (!parts.length) return "未公开";
  return parts.slice(0, 2).join(" · ") + (parts.length > 2 ? ` · +${parts.length - 2}` : "");
}

function workshopSearchBlob(workshop) {
  const research = getResearch(workshop);
  const metadata = getMetadata(workshop);
  const organizers = research.organizers || metadata.organizers || [];
  const keynotes = research.keynotes || [];
  const challengeDetails = research.challenge_details || [];
  const papers = research.papers || metadata.papers || [];

  const pieces = [
    workshop.id,
    workshop.slug,
    workshop.title,
    workshop.short_name,
    workshop.summary_zh,
    workshop.main_organizer,
    workshop.main_contact_email,
    workshop.category?.label_zh,
    workshop.duration,
    workshop.official_workshop_url,
    workshop.cfp_url,
    workshop.submission_url,
    research.location,
    research.deadline_urgency,
    ...(workshop.topics_zh || []),
    ...(research.tracks || []),
    ...(organizers || []).flatMap((org) => [org.name, org.affiliation, org.email]),
    ...(keynotes || []).flatMap((speaker) => [speaker.speaker_name, speaker.affiliation, speaker.talk_title]),
    ...(challengeDetails || []).flatMap((item) => [item.challenge_name, item.platform, item.task, item.input]),
    ...(research.challenges || []),
    ...(papers || []).map((paper) => paper.title),
  ];

  return pieces.filter(Boolean).join(" ").toLowerCase();
}

function sortWorkshops(list) {
  const copy = [...list];
  switch (state.sort) {
    case "deadline":
      return copy.sort((a, b) => {
        const ad = a.important_dates?.submission_deadline || getResearch(a).important_dates?.submission_deadline || "9999-12-31";
        const bd = b.important_dates?.submission_deadline || getResearch(b).important_dates?.submission_deadline || "9999-12-31";
        return ad.localeCompare(bd) || a.id - b.id;
      });
    case "challenge":
      return copy.sort((a, b) => Number(isChallenge(b)) - Number(isChallenge(a)) || a.id - b.id);
    case "title":
      return copy.sort((a, b) => a.title.localeCompare(b.title, "zh-Hans-CN") || a.id - b.id);
    case "id":
    default:
      return copy.sort((a, b) => a.id - b.id);
  }
}

function filteredWorkshops() {
  const query = state.query.trim().toLowerCase();
  return sortWorkshops(
    getWorkshops().filter((workshop) => {
      if (state.category !== "all" && workshop.category?.id !== state.category) return false;
      if (state.filter === "challenge" && !isChallenge(workshop)) return false;
      if (state.filter === "keynote" && !hasKeynote(workshop)) return false;
      if (state.filter === "deadline" && !hasDeadline(workshop)) return false;
      if (state.filter === "enriched" && workshop.status !== "enriched") return false;
      if (query && !workshopSearchBlob(workshop).includes(query)) return false;
      return true;
    }),
  );
}

function createChip(text) {
  const chip = document.createElement("span");
  chip.className = "meta-chip";
  chip.textContent = text;
  return chip;
}

function createTag(text) {
  const tag = document.createElement("span");
  tag.className = "tag";
  tag.textContent = text;
  return tag;
}

function createLink(label, href) {
  const link = document.createElement("a");
  link.className = "link-button";
  link.href = href;
  link.textContent = label;
  if (href.startsWith("http")) {
    link.target = "_blank";
    link.rel = "noreferrer";
  }
  return link;
}

function renderCategories() {
  els.categoryRail.replaceChildren();
  state.data.categories.forEach((category) => {
    const node = els.categoryTemplate.content.firstElementChild.cloneNode(true);
    node.dataset.category = category.id;
    node.classList.toggle("active", state.category === category.id);
    node.querySelector(".category-count").textContent = category.workshop_count;
    node.querySelector(".category-label").textContent = category.label_zh;
    node.querySelector(".category-desc").textContent = category.description_en;
    node.addEventListener("click", () => {
      state.category = state.category === category.id ? "all" : category.id;
      renderAll();
    });
    els.categoryRail.append(node);
  });
}

function renderWorkshopCard(workshop, index) {
  const research = getResearch(workshop);
  const metadata = getMetadata(workshop);
  const papers = research.papers || metadata.papers || [];
  const paperCount = papers.length || workshop.paper_count || 0;
  const tagItems = [...new Set([...(workshop.topics_zh || []), ...(research.tracks || [])])].filter(Boolean);

  const node = els.workshopTemplate.content.firstElementChild.cloneNode(true);
  node.dataset.id = String(workshop.id);
  node.style.animationDelay = `${Math.min(index * 18, 240)}ms`;

  node.querySelector(".workshop-id").textContent = `#${String(workshop.id).padStart(3, "0")}`;
  const status = node.querySelector(".status-pill");
  status.textContent = humanStatus(workshop);
  status.classList.toggle("challenge", isChallenge(workshop));

  node.querySelector("h3").textContent = workshop.title;
  node.querySelector(".summary").textContent = workshop.summary_zh || "暂无摘要。";

  const metaRow = node.querySelector(".meta-row");
  metaRow.replaceChildren(
    createChip(workshop.category?.label_zh || "未分类"),
    createChip(formatDuration(workshop.duration || research.duration || metadata.duration)),
    createChip(summarizeDeadline(workshop)),
    createChip(research.deadline_urgency || (hasDeadline(workshop) ? "Deadline set" : "No deadline")),
    createChip(paperCount ? `${paperCount} paper${paperCount === 1 ? "" : "s"}` : "No papers"),
  );

  const tagRow = node.querySelector(".tag-row");
  const visibleTags = tagItems.slice(0, 8);
  tagRow.replaceChildren(...visibleTags.map(createTag));
  if (tagItems.length > visibleTags.length) {
    tagRow.append(createTag(`+${tagItems.length - visibleTags.length}`));
  }

  node.querySelector(".category").textContent = workshop.category?.label_zh || "未分类";
  node.querySelector(".deadline").textContent = summarizeDeadline(workshop);
  node.querySelector(".duration").textContent = formatDuration(workshop.duration || research.duration || metadata.duration);
  node.querySelector(".location").textContent = summarizeLocation(workshop);
  node.querySelector(".organizer").textContent = summarizeOrganizers(workshop);
  node.querySelector(".keynotes").textContent = summarizeKeynotes(workshop);
  node.querySelector(".challenge").textContent = summarizeChallenges(workshop);
  node.querySelector(".papers").textContent = summarizePapers(workshop);

  const linkSpecs = [
    workshop.metainfo_path ? { label: "Metadata", href: localFileHref(`${workshop.metainfo_path}/metadata.json`) } : null,
    workshop.metainfo_path ? { label: "Research", href: localFileHref(`${workshop.metainfo_path}/research.json`) } : null,
    workshop.metainfo_path ? { label: "README", href: localFileHref(`${workshop.metainfo_path}/README.md`) } : null,
    workshop.interpretation_path ? { label: "Interpretation", href: localFileHref(workshop.interpretation_path) } : null,
    workshop.paper_index_path ? { label: "Paper index", href: localFileHref(workshop.paper_index_path) } : null,
    workshop.official_workshop_url ? { label: "Official", href: workshop.official_workshop_url } : null,
    workshop.cfp_url ? { label: "CFP", href: workshop.cfp_url } : null,
    workshop.submission_url ? { label: "Submission", href: workshop.submission_url } : null,
  ].filter(Boolean);

  const links = node.querySelector(".links");
  links.replaceChildren(...linkSpecs.map((spec) => createLink(spec.label, spec.href)));

  return node;
}

function renderWorkshops() {
  const workshops = filteredWorkshops();
  els.workshopGrid.replaceChildren();
  els.emptyState.hidden = workshops.length > 0;

  const category = state.data.categories.find((item) => item.id === state.category);
  els.resultTitle.textContent = category ? category.label_zh : "全部 Workshop";
  els.resultMeta.textContent = `${workshops.length} / ${getWorkshops().length} visible`;

  workshops.forEach((workshop, index) => {
    els.workshopGrid.append(renderWorkshopCard(workshop, index));
  });
}

function hydrateStats() {
  const workshops = getWorkshops();
  els.lastVerified.textContent = `Last verified: ${state.data.last_verified_at}`;
  els.totalCount.textContent = workshops.length;
  els.challengeCount.textContent = workshops.filter(isChallenge).length;
  els.deadlineCount.textContent = workshops.filter(hasDeadline).length;
  els.enrichedCount.textContent = workshops.filter((w) => w.status === "enriched").length;
  els.categoryCount.textContent = state.data.categories.length;
}

function renderAll() {
  hydrateStats();
  renderCategories();
  renderWorkshops();
}

els.searchInput.addEventListener("input", (event) => {
  state.query = event.target.value;
  renderAll();
});

els.sortSelect.addEventListener("change", (event) => {
  state.sort = event.target.value;
  renderAll();
});

els.filters.forEach((button) => {
  button.addEventListener("click", () => {
    state.filter = button.dataset.filter;
    els.filters.forEach((item) => item.classList.toggle("active", item === button));
    renderAll();
  });
});

els.resetCategory.addEventListener("click", () => {
  state.category = "all";
  renderAll();
});

if (!state.data) {
  els.resultMeta.textContent = "未找到本地数据。请确认 data.js 已生成。";
  els.emptyState.hidden = false;
  els.emptyState.textContent = "本地数据未加载。";
} else {
  renderAll();
}
