/*
==========================================================
Frontend Interaction Layer

Responsibilities:
- Capture user input
- Call backend endpoints
- Render responses
- Manage UI state

No backend logic.
==========================================================
*/
const messages = document.getElementById(
    "chatMessages"
);

const input = document.getElementById(
    "userInput"
);

const sendButton = document.getElementById(
    "sendButton"
);

const status = document.getElementById(
    "statusIndicator"
);


function appendMessage(
    role,
    text
) {

    const wrapper =
        document.createElement(
            "div"
        );

    wrapper.className =
        `message ${role}`;


    const content =
        document.createElement(
            "div"
        );

    content.className =
        "message-content";

    content.textContent =
        text;

    wrapper.appendChild(
        content
    );

    messages.appendChild(
        wrapper
    );

    messages.scrollTop =
        messages.scrollHeight;
}


function setLoading(
    active
) {

    sendButton.disabled =
        active;

    status.textContent =
        active
            ? "Thinking..."
            : "Ready";
}


async function sendMessage() {

    const message =
        input.value.trim();

    if (!message) {
        return;
    }

    appendMessage(
        "user",
        message
    );

    input.value = "";

    setLoading(
        true
    );

    try {

        const response =
            await fetch(
                "/main/chat",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json",
                    },

                    body:
                        JSON.stringify(
                            {
                                message
                            }
                        ),
                }
            );

        const data =
            await response.json();

        appendMessage(
            "assistant",
            data.response
            ||
            data.output
            ||
            "No response received"
        );

    } catch (error) {

        appendMessage(
            "assistant",
            "Error communicating with server."
        );

    } finally {

        setLoading(
            false
        );
    }
}


sendButton.addEventListener(
    "click",
    sendMessage
);


input.addEventListener(
    "keydown",
    function (event) {

        if (
            event.key === "Enter"
            &&
            !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();
        }
    }
);

console.log("JS LOADED")