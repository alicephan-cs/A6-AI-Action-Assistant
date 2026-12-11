const messageInput = document.getElementById("message");
const extractButton = document.getElementById("extract-btn");
const extractionStatus = document.getElementById("extraction-status");
const reviewList = document.getElementById("review-list");
const taskList = document.getElementById("task-list");


async function apiRequest(url, method = "GET", body = null) {
    const options = { method };

    if (body !== null) {
        options.headers = {
            "Content-Type": "application/json"
        };
        options.body = JSON.stringify(body);
    }

    const response = await fetch(url, options);
    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Request failed.");
    }

    return data;
}


function showEmpty(container, message) {
    const paragraph = document.createElement("p");
    paragraph.className = "empty-state";
    paragraph.textContent = message;
    container.replaceChildren(paragraph);
}


function makeButton(text, className, handler) {
    const button = document.createElement("button");

    button.type = "button";
    button.textContent = text;
    button.className = className;

    button.addEventListener("click", handler);

    return button;
}


function createTaskFields(task) {
    const container = document.createElement("div");

    const titleLabel = document.createElement("label");
    titleLabel.textContent = "Task title";

    const title = document.createElement("input");
    title.type = "text";
    title.className = "task-input";
    title.value = task.title;
    titleLabel.appendChild(title);

    const deadlineLabel = document.createElement("label");
    deadlineLabel.textContent = "Deadline";

    const deadline = document.createElement("input");
    deadline.type = "text";
    deadline.className = "task-input";
    deadline.value = task.deadline || "";
    deadline.placeholder = "No deadline specified";
    deadlineLabel.appendChild(deadline);

    const requirementsLabel = document.createElement("label");
    requirementsLabel.textContent = "Requirements (one per line)";

    const requirements = document.createElement("textarea");
    requirements.className = "task-input";
    requirements.rows = 4;
    requirements.value = task.requirements.join("\n");
    requirementsLabel.appendChild(requirements);

    container.append(
        titleLabel,
        deadlineLabel,
        requirementsLabel
    );

    return {
        container,

        getValues() {
            return {
                title: title.value.trim(),
                deadline: deadline.value.trim() || null,
                requirements: requirements.value
                    .split("\n")
                    .map(item => item.trim())
                    .filter(Boolean)
            };
        }
    };
}


extractButton.addEventListener("click", async () => {
    const message = messageInput.value.trim();

    if (!message) {
        extractionStatus.textContent = "Please enter a message.";
        return;
    }

    if (reviewList.querySelector(".task-card")) {
        if (!window.confirm("Replace the tasks awaiting review?")) {
            return;
        }
    }

    extractButton.disabled = true;
    extractButton.textContent = "Extracting...";
    extractionStatus.textContent = "AI is analyzing your message...";

    try {
        const data = await apiRequest(
            "/api/extract",
            "POST",
            { message }
        );

        displayReviewTasks(data.tasks);

        extractionStatus.textContent =
            `${data.tasks.length} task(s) extracted. Please review them.`;

    } catch (error) {
        extractionStatus.textContent = error.message;

    } finally {
        extractButton.disabled = false;
        extractButton.textContent = "Extract Tasks";
    }
});


function removeReviewCard(card) {
    card.remove();

    if (!reviewList.querySelector(".task-card")) {
        showEmpty(reviewList, "No tasks awaiting review.");
    }
}


function displayReviewTasks(tasks) {
    reviewList.replaceChildren();

    if (tasks.length === 0) {
        showEmpty(reviewList, "No actionable tasks found.");
        return;
    }

    tasks.forEach(task => {
        const card = document.createElement("div");
        card.className = "task-card";

        const fields = createTaskFields(task);

        const actions = document.createElement("div");
        actions.className = "task-actions";

        const status = document.createElement("p");
        status.className = "task-status";
        status.setAttribute("role", "status");

        const confirmButton = makeButton(
            "Confirm & Save",
            "primary-btn",
            async () => {
                const values = fields.getValues();

                if (!values.title) {
                    status.textContent = "Task title is required.";
                    return;
                }

                confirmButton.disabled = true;
                discardButton.disabled = true;

                try {
                    await apiRequest(
                        "/api/tasks",
                        "POST",
                        values
                    );

                    removeReviewCard(card);

                    extractionStatus.textContent =
                        "Task confirmed and saved.";

                    await loadDashboard();

                } catch (error) {
                    status.textContent = error.message;
                    confirmButton.disabled = false;
                    discardButton.disabled = false;
                }
            }
        );

        const discardButton = makeButton(
            "Discard Task",
            "discard-btn",
            () => {
                removeReviewCard(card);

                extractionStatus.textContent =
                    "Task discarded. It has not been saved.";
            }
        );

        actions.append(confirmButton, discardButton);

        card.append(fields.container, actions, status);
        reviewList.appendChild(card);
    });
}


async function loadDashboard() {
    try {
        const data = await apiRequest("/api/tasks");
        displayDashboard(data.tasks);

    } catch (error) {
        showEmpty(taskList, error.message);
    }
}


function displayDashboard(tasks) {
    taskList.replaceChildren();

    if (tasks.length === 0) {
        showEmpty(taskList, "No confirmed tasks yet.");
        return;
    }

    const summary = document.createElement("p");
    const completedCount = tasks.filter(task => task.completed).length;

    summary.className = "dashboard-summary";
    summary.textContent =
        `${tasks.length} saved | ` +
        `${tasks.length - completedCount} pending | ` +
        `${completedCount} completed`;

    taskList.appendChild(summary);

    tasks.forEach(task => {
        const card = document.createElement("div");
        card.className = "task-card dashboard-card";

        if (task.completed) {
            card.classList.add("completed-card");
        }

        const badge = document.createElement("span");
        badge.className = task.completed
            ? "badge completed-badge"
            : "badge pending-badge";

        badge.textContent = task.completed
            ? "Completed"
            : "Pending";

        const title = document.createElement("h3");
        title.textContent = task.title;

        const deadline = document.createElement("p");
        deadline.textContent =
            "Deadline: " + (task.deadline || "Not specified");

        const requirementsLabel = document.createElement("strong");
        requirementsLabel.textContent = "Requirements:";

        const requirements = document.createElement("ul");

        const items = task.requirements.length
            ? task.requirements
            : ["None specified"];

        items.forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            requirements.appendChild(li);
        });

        const actions = document.createElement("div");
        actions.className = "task-actions";

        const status = document.createElement("p");
        status.className = "task-status";
        status.setAttribute("role", "status");

        const completeButton = makeButton(
            task.completed ? "Reopen Task" : "Mark Completed",
            "primary-btn",
            async () => {
                completeButton.disabled = true;

                try {
                    await apiRequest(
                        `/api/tasks/${task.id}/complete`,
                        "PATCH",
                        { completed: !task.completed }
                    );

                    await loadDashboard();

                } catch (error) {
                    status.textContent = error.message;
                    completeButton.disabled = false;
                }
            }
        );

        const editButton = makeButton(
            "Edit",
            "secondary-btn",
            () => editDashboardTask(card, task)
        );

        const deleteButton = makeButton(
            "Delete",
            "discard-btn",
            async () => {
                if (!window.confirm("Delete this task?")) {
                    return;
                }

                deleteButton.disabled = true;

                try {
                    await apiRequest(
                        `/api/tasks/${task.id}`,
                        "DELETE"
                    );

                    await loadDashboard();

                } catch (error) {
                    status.textContent = error.message;
                    deleteButton.disabled = false;
                }
            }
        );

        actions.append(
            completeButton,
            editButton,
            deleteButton
        );

        card.append(
            badge,
            title,
            deadline,
            requirementsLabel,
            requirements,
            actions,
            status
        );

        taskList.appendChild(card);
    });
}


function editDashboardTask(card, task) {
    card.replaceChildren();

    const fields = createTaskFields(task);

    const actions = document.createElement("div");
    actions.className = "task-actions";

    const status = document.createElement("p");
    status.className = "task-status";
    status.setAttribute("role", "status");

    const saveButton = makeButton(
        "Save Changes",
        "primary-btn",
        async () => {
            const values = fields.getValues();

            if (!values.title) {
                status.textContent = "Task title is required.";
                return;
            }

            saveButton.disabled = true;

            try {
                await apiRequest(
                    `/api/tasks/${task.id}`,
                    "PUT",
                    values
                );

                await loadDashboard();

            } catch (error) {
                status.textContent = error.message;
                saveButton.disabled = false;
            }
        }
    );

    const cancelButton = makeButton(
        "Cancel",
        "secondary-btn",
        loadDashboard
    );

    actions.append(saveButton, cancelButton);
    card.append(fields.container, actions, status);
}


loadDashboard();
