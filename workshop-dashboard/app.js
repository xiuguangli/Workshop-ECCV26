const bundle = window.ECCV_WORKSHOP_DASHBOARD_DATA;

const state = {
  data: bundle?.data ?? null,
  category: "all",
  filter: "all",
  sort: "id",
  query: "",
  selectedId: null,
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
  detailPanel: document.querySelector("#detailPanel"),
};

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function formatDate(value) {
  if (!value) return "未公开";
  if (/^\d{4}-\d{2}-\d{2}$/.test(value)) return value;
  return value;
}

function formatBool(value) {
  if (value === true) return "是";
  if (value === false) return "否";
  return "未公开";
}

function compactSummary(summary) {
  if (!summary) return "暂无摘要。";
  return summary.length > 170 ? `${summary.slice(0, 170)}…` : summary;
}

function isChallenge(workshop) {
  return workshop.activities?.has_challenge === true;
}

function hasKeynote(workshop) {
  return workshop.activities?.has_keynote === true;
}

function hasDeadline(workshop) {
  return Boolean(workshop.important_dates?.submission_deadline);
}

function localFileHref(path) {
  return `../${path}`;
}

function getWorkshops() {
  return state.data.workshops;
}

function getSelectedWorkshop() {
  const filtered = filteredWorkshops();
  if (!filtered.length) return null;
  const selected = filtered.find((item) => item.id === state.selectedId);
  return selected || filtered[0];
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

function workshopSearchBlob(workshop) {
  const pieces = [
    workshop.id,
    workshop.title,
    workshop.summary_zh,
    workshop.main_contact_email,
    workshop.main_organizer,
    workshop.category?.label_zh,
    ...(workshop.topics_zh || []),
    ...(workshop.research?.tracks || []),
    ...(workshop.research?.keynotes || []).map((k) => `${k.speaker_name} ${k.affiliation || ""}`),
  ];
  return pieces.join(" ").toLowerCase();
}

function sortWorkshops(list) {
  const copy = [...list];
  switch (state.sort) {
    case "deadline":
      return copy.sort((a, b) => {
        const ad = a.important_dates?.submission_deadline || "9999-12-31";
        const bd = b.important_dates?.submission_deadline || "9999-12-31";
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

function renderWorkshopCard(workshop, index) {
  const node = els.workshopTemplate.content.firstElementChild.cloneNode(true);
  node.dataset.id = String(workshop.id);
  node.style.animationDelay = `${Math.min(index * 18, 240)}ms`;
  node.classList.toggle("selected", workshop.id === state.selectedId);

  node.querySelector(".workshop-id").textContent = `#${String(workshop.id).padStart(3, "0")}`;
  const status = node.querySelector(".status-pill");
  status.textContent = isChallenge(workshop)
    ? "Challenge"
    : hasKeynote(workshop)
      ? "Keynote"
      : workshop.status;
  status.classList.toggle("challenge", isChallenge(workshop));

  node.querySelector("h3").textContent = workshop.title;
  node.querySelector(".summary").textContent = compactSummary(workshop.summary_zh);
  node.querySelector(".category").textContent = workshop.category?.label_zh || "未分类";
  node.querySelector(".deadline").textContent = formatDate(workshop.important_dates?.submission_deadline);
  node.querySelector(".duration").textContent = workshop.duration;
  node.querySelector(".contact").textContent = workshop.main_contact_email;
  node.querySelector(".deadline-chip").textContent = hasDeadline(workshop)
    ? `Deadline ${formatDate(workshop.important_dates?.submission_deadline)}`
    : "No public deadline";
  node.querySelector(".track-chip").textContent = workshop.research?.tracks?.length
    ? `${workshop.research.tracks.length} tracks`
    : "No track";

  const tagRow = node.querySelector(".tag-row");
  (workshop.topics_zh || []).slice(0, 5).forEach((topic) => {
    const tag = document.createElement("span");
    tag.className = "tag";
    tag.textContent = topic;
    tagRow.append(tag);
  });

  const links = node.querySelector(".links");
  addLink(links, "Metadata", localFileHref(`${workshop.metainfo_path}/metadata.json`));
  addLink(links, "Research", localFileHref(`${workshop.metainfo_path}/research.json`));
  addLink(links, "README", localFileHref(`${workshop.metainfo_path}/README.md`));
  if (workshop.official_workshop_url) addLink(links, "Official", workshop.official_workshop_url);

  const activate = () => {
    state.selectedId = workshop.id;
    renderAll(false);
  };
  node.addEventListener("click", activate);
  node.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      activate();
    }
  });
  node.querySelector(".select-button").addEventListener("click", (event) => {
    event.stopPropagation();
    activate();
  });

  return node;
}

function addLink(container, label, href) {
  const link = document.createElement("a");
  link.className = "link-button";
  link.href = href;
  link.textContent = label;
  if (href.startsWith("http")) {
    link.target = "_blank";
    link.rel = "noreferrer";
  }
  container.append(link);
}

function renderWorkshops() {
  const workshops = filteredWorkshops();
  els.workshopGrid.replaceChildren();
  els.emptyState.hidden = workshops.length > 0;

  const category = state.data.categories.find((item) => item.id === state.category);
  els.resultTitle.textContent = category ? category.label_zh : "全部 Workshop";
  els.resultMeta.textContent = `${workshops.length} / ${state.data.workshops.length} visible`;

  workshops.forEach((workshop, index) => {
    els.workshopGrid.append(renderWorkshopCard(workshop, index));
  });
}

function section(title, bodyHtml) {
  return `
    <section class="detail-section">
      <h4>${escapeHtml(title)}</h4>
      <div>${bodyHtml}</div>
    </section>
  `;
}

function pillList(items, className = "tag") {
  return items.map((item) => `<span class="${className}">${escapeHtml(item)}</span>`).join("");
}

function linkList(items) {
  return items
    .map(
      (item) =>
        `<a class="link-button" href="${escapeHtml(item.href)}"${
          item.href.startsWith("http") ? ' target="_blank" rel="noreferrer"' : ""
        }>${escapeHtml(item.label)}</a>`,
    )
    .join("");
}

function renderDetailPanel(workshop) {
  if (!workshop) {
    els.detailPanel.innerHTML = `
      <div class="detail-card detail-empty">
        <p class="eyebrow">Detail</p>
        <h3>没有匹配的 workshop</h3>
        <p>换个搜索词、切换分类，或者重置筛选后再看。</p>
      </div>
    `;
    return;
  }

  const research = workshop.research || {};
  const metadata = workshop.metadata || {};
  const organizers = research.organizers || metadata.organizers || [];
  const importantDates = workshop.important_dates || metadata.important_dates || {};
  const activities = workshop.activities || metadata.activities || {};
  const sources = research.source_log || metadata.sources || [];
  const papers = research.papers || metadata.papers || [];
  const relatedResources = research.related_resources || [];
  const keynotes = research.keynotes || [];
  const tracks = research.tracks || [];
  const challenges = research.challenges || [];
  const feasibility = research.participation_feasibility || {};
  const psi = research.paper_submission_info || {};

  const challengeHtml = challenges.length
    ? challenges
        .map(
          (challenge) => `
            <div class="challenge-card">
              <div class="challenge-head">
                <strong>${escapeHtml(challenge.challenge_name)}</strong>
                <span class="meta-chip">${escapeHtml(challenge.platform || "Platform TBD")}</span>
              </div>
              <p>${escapeHtml(challenge.task || challenge.input || "")}</p>
              <dl class="mini-dl">
                <div><dt>Deadline</dt><dd>${escapeHtml(formatDate(challenge.submission_deadline))}</dd></div>
                <div><dt>Registration</dt><dd>${challenge.registration_url ? `<a href="${escapeHtml(challenge.registration_url)}" target="_blank" rel="noreferrer">open</a>` : "未公开"}</dd></div>
                <div><dt>Leaderboard</dt><dd>${challenge.leaderboard_url ? `<a href="${escapeHtml(challenge.leaderboard_url)}" target="_blank" rel="noreferrer">open</a>` : "未公开"}</dd></div>
                <div><dt>Metrics</dt><dd>${escapeHtml((challenge.evaluation?.metrics || []).join(" / ") || "未公开")}</dd></div>
              </dl>
              <p class="mini-note">${escapeHtml(challenge.output || "")}</p>
            </div>
          `,
        )
        .join("")
    : '<p class="muted">暂无公开确认的 challenge。</p>';

  const keynoteHtml = keynotes.length
    ? `<ul class="detail-list">${keynotes
        .map((k) => `<li><strong>${escapeHtml(k.speaker_name)}</strong> · ${escapeHtml(k.affiliation || "未公开")}${k.talk_title ? ` · ${escapeHtml(k.talk_title)}` : ""}</li>`)
        .join("")}</ul>`
    : '<p class="muted">暂无公开确认的 keynote。</p>';

  const papersHtml = papers.length
    ? `<ul class="detail-list">${papers
        .map(
          (p) =>
            `<li><a href="${escapeHtml(p.paper_url)}" target="_blank" rel="noreferrer">${escapeHtml(p.title)}</a>${p.publish_date ? ` · ${escapeHtml(p.publish_date)}` : ""}</li>`,
        )
        .join("")}</ul>`
    : '<p class="muted">暂无公开确认的代表论文。</p>';

  const resourcesHtml = relatedResources.length
    ? linkList(relatedResources.map((href) => ({ label: href.replace(/^https?:\/\//, ""), href })))
    : '<p class="muted">暂无公开资源列表。</p>';

  const organizerHtml = organizers.length
    ? `<ul class="detail-list">${organizers
        .map((org) => `<li><strong>${escapeHtml(org.name)}</strong> · ${escapeHtml(org.affiliation || "未公开")}${org.email ? ` · ${escapeHtml(org.email)}` : ""}</li>`)
        .join("")}</ul>`
    : '<p class="muted">暂无公开组织者信息。</p>';

  const timeline = [
    ["Submission", importantDates.submission_deadline],
    ["Notification", importantDates.notification_date],
    ["Camera-ready", importantDates.camera_ready],
    ["Workshop", importantDates.workshop_date],
  ]
    .map(([label, value]) => `<div class="timeline-item"><span>${escapeHtml(label)}</span><strong>${escapeHtml(formatDate(value))}</strong></div>`)
    .join("");

  const files = [
    { label: "Metadata JSON", href: localFileHref(`${workshop.metainfo_path}/metadata.json`) },
    { label: "Research JSON", href: localFileHref(`${workshop.metainfo_path}/research.json`) },
    { label: "README", href: localFileHref(`${workshop.metainfo_path}/README.md`) },
    { label: "Interpretation", href: localFileHref(`${workshop.interpretation_path}`) },
  ];
  if (workshop.official_workshop_url) {
    files.push({ label: "Official site", href: workshop.official_workshop_url });
  }

  els.detailPanel.innerHTML = `
    <div class="detail-card">
      <div class="detail-topline">
        <span class="detail-id">#${String(workshop.id).padStart(3, "0")}</span>
        <span class="status-pill ${isChallenge(workshop) ? "challenge" : ""}">${escapeHtml(
          isChallenge(workshop) ? "Challenge" : hasKeynote(workshop) ? "Keynote" : workshop.status,
        )}</span>
      </div>
      <h3>${escapeHtml(workshop.title)}</h3>
      <p class="detail-summary">${escapeHtml(workshop.summary_zh || "暂无摘要。")}</p>

      <div class="detail-chip-row">
        <span class="meta-chip">${escapeHtml(workshop.category?.label_zh || "未分类")}</span>
        <span class="meta-chip">${escapeHtml(workshop.duration)}</span>
        <span class="meta-chip">${escapeHtml(workshop.short_name || "暂无简称")}</span>
        <span class="meta-chip">${hasDeadline(workshop) ? `Deadline ${escapeHtml(formatDate(importantDates.submission_deadline))}` : "No deadline"}</span>
      </div>

      ${section(
        "Timeline",
        `<div class="timeline-grid">${timeline}</div>`,
      )}

      ${section(
        "Basics",
        `<dl class="detail-dl">
          <div><dt>Main organizer</dt><dd>${escapeHtml(workshop.main_organizer || "未公开")}</dd></div>
          <div><dt>Contact</dt><dd>${escapeHtml(workshop.main_contact_email || "未公开")}</dd></div>
          <div><dt>Official site</dt><dd>${workshop.official_workshop_url ? `<a href="${escapeHtml(workshop.official_workshop_url)}" target="_blank" rel="noreferrer">open</a>` : "未公开"}</dd></div>
          <div><dt>Location</dt><dd>${escapeHtml(research.location || metadata.location || "Malmö, Sweden")}</dd></div>
        </dl>`,
      )}

      ${section("Organizers", organizerHtml)}

      ${tracks.length ? section("Tracks", `<div class="pill-wrap">${pillList(tracks)}</div>`) : ""}

      ${section("Activities", `<div class="pill-wrap">${pillList([
        `Challenge: ${formatBool(activities.has_challenge)}`,
        `Keynote: ${formatBool(activities.has_keynote)}`,
        `Panel: ${formatBool(activities.has_panel)}`,
        `Schedule: ${formatBool(activities.has_schedule)}`,
      ], "meta-chip")}</div>`) }

      ${challenges.length ? section("Challenges", challengeHtml) : ""}

      ${keynotes.length ? section("Keynotes", keynoteHtml) : ""}

      ${section(
        "Submission / publication",
        `<div class="detail-grid">
          <div><span>Format</span><strong>${escapeHtml(psi.paper_submission_format || "未公开")}</strong></div>
          <div><span>Review</span><strong>${escapeHtml(psi.review_type || "未公开")}</strong></div>
          <div><span>Publication</span><strong>${escapeHtml(psi.publication_venue || "未公开")}</strong></div>
          <div><span>Double blind</span><strong>${escapeHtml(formatBool(psi.double_blind))}</strong></div>
        </div>`,
      )}

      ${section(
        "Feasibility",
        `<div class="detail-grid">
          <div><span>Difficulty</span><strong>${escapeHtml(feasibility.participation_difficulty || "未公开")}</strong></div>
          <div><span>Compute</span><strong>${escapeHtml(feasibility.required_compute || "未公开")}</strong></div>
          <div><span>Team size</span><strong>${escapeHtml(feasibility.team_size_recommendation || "未公开")}</strong></div>
          <div><span>Deadline urgency</span><strong>${escapeHtml(feasibility.deadline_urgency || "未公开")}</strong></div>
        </div>`,
      )}

      ${section(
        "Resources",
        `<div class="pill-wrap">${resourcesHtml}</div><div class="pill-wrap">${linkList(files)}</div>`,
      )}

      ${papers.length ? section("Representative papers", papersHtml) : ""}

      ${research.previous_editions?.length ? section("Previous editions", `<ul class="detail-list">${research.previous_editions.map((item) => `<li>${escapeHtml(item.year)} · ${escapeHtml(item.url)}</li>`).join("")}</ul>`) : ""}

      ${research.gaps?.length ? section("Gaps", `<ul class="detail-list">${research.gaps.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`) : ""}

      ${research.student_action_items?.length ? section("Action items", `<ul class="detail-list">${research.student_action_items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`) : ""}

      ${sources.length ? section("Sources", `<ul class="detail-list">${sources.map((item) => `<li><a href="${escapeHtml(item.url)}" target="_blank" rel="noreferrer">${escapeHtml(item.type)}</a> · ${escapeHtml(item.note || "")}</li>`).join("")}</ul>`) : ""}
    </div>
  `;
}

function renderAll(keepSelection = true) {
  hydrateStats();
  renderCategories();
  renderWorkshops();

  if (!keepSelection && state.selectedId == null) {
    // no-op
  }

  const selected = getSelectedWorkshop();
  if (selected) {
    state.selectedId = selected.id;
  }
  renderDetailPanel(selected);

  // Sync card selection highlighting after detail selection may have changed.
  [...els.workshopGrid.querySelectorAll(".workshop-card")].forEach((card) => {
    card.classList.toggle("selected", Number(card.dataset.id) === state.selectedId);
  });
}

els.searchInput.addEventListener("input", (event) => {
  state.query = event.target.value;
  state.selectedId = null;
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
    state.selectedId = null;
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
