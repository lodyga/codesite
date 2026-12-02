const serverSearch = document.querySelector("[data-server-search]");

if (serverSearch) {
  const serverGroups = document.querySelectorAll("[data-server-group]");
  const emptyState = document.querySelector("[data-server-search-empty]");

  serverSearch.addEventListener("input", () => {
    const query = serverSearch.value.trim().toLocaleLowerCase();
    let visibleServerCount = 0;

    serverGroups.forEach((group) => {
      const provider = group.querySelector("h3").textContent.toLocaleLowerCase();
      let visibleGroupServerCount = 0;

      group.querySelectorAll("li").forEach((server) => {
        const matches = !query
          || provider.includes(query)
          || server.textContent.toLocaleLowerCase().includes(query);

        server.hidden = !matches;
        if (matches) visibleGroupServerCount += 1;
      });

      group.hidden = visibleGroupServerCount === 0;
      visibleServerCount += visibleGroupServerCount;
    });

    emptyState.hidden = visibleServerCount !== 0;
  });
}
