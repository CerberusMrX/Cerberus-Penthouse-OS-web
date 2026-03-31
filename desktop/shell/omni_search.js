document.getElementById('omni-input').addEventListener('input', async (e) => {
    const query = e.target.value.toLowerCase();
    const resultsContainer = document.getElementById('omni-results');
    resultsContainer.innerHTML = '';

    if (!query) return;

    // 1. App Search
    const apps = [
        { name: 'Neural Shell', icon: '📟', id: 'AITerm' },
        { name: 'Sentinel Hub', icon: '🛡️', id: 'Sentinel' },
        { name: 'NeuroExplorer', icon: '📂', id: 'Explorer' },
        { name: 'Personalization', icon: '⚙️', id: 'Settings' },
        { name: 'Forge ADE', icon: '🔨', id: 'Forge' }
    ];

    const filteredApps = apps.filter(app => app.name.toLowerCase().includes(query));
    filteredApps.forEach(app => {
        const div = document.createElement('div');
        div.className = 'omni-item';
        div.innerHTML = `<span>${app.icon}</span> <span>${app.name}</span> <span style="margin-left:auto; font-size:0.6rem; opacity:0.5;">APPLICATION</span>`;
        div.onclick = () => { openApp(app.id); toggleOmniSearch(); document.getElementById('omni-input').value = ''; };
        resultsContainer.appendChild(div);
    });

    // 2. Simple Math / AI Command
    if (query.match(/[0-9+\-*/().]/)) {
        try {
            const result = eval(query);
            if (typeof result === 'number') {
                const div = document.createElement('div');
                div.className = 'omni-item';
                div.innerHTML = `<span>🔢</span> <span>Result: ${result}</span>`;
                resultsContainer.appendChild(div);
            }
        } catch (e) { }
    }

    // 3. File Search (Mocked for now, calling API)
    if (query.length > 2) {
        try {
            const res = await fetch('/api/command', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ command: `list files` })
            });
            const data = await res.json();
            if (data.status === 'SUCCESS') {
                const files = data.files.filter(f => f.path.toLowerCase().includes(query));
                files.forEach(f => {
                    const div = document.createElement('div');
                    div.className = 'omni-item';
                    div.innerHTML = `<span>📄</span> <span>${f.path}</span> <span style="margin-left:auto; font-size:0.6rem; opacity:0.5;">FILE</span>`;
                    div.onclick = () => {
                        openApp('Explorer');
                        toggleOmniSearch();
                        document.getElementById('omni-input').value = '';
                    };
                    resultsContainer.appendChild(div);
                });
            }
        } catch (e) { }
    }

    // 4. Workspace Search
    const workspaces = ['Default', 'Research', 'Development', 'Security'];
    const filteredWorkspaces = workspaces.filter(w => w.toLowerCase().includes(query));
    filteredWorkspaces.forEach(w => {
        const div = document.createElement('div');
        div.className = 'omni-item';
        div.innerHTML = `<span>🏢</span> <span>Switch to ${w} Workspace</span> <span style="margin-left:auto; font-size:0.6rem; opacity:0.5;">WORKSPACE</span>`;
        div.onclick = async () => {
            await fetch('/api/workspace', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name: w })
            });
            toggleOmniSearch();
            document.getElementById('omni-input').value = '';
            speak(`Switching to ${w} workspace.`);
        };
        resultsContainer.appendChild(div);
    });
});
