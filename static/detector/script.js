document.addEventListener(
    "DOMContentLoaded",
    function () {

        const form =
            document.getElementById(
                "prediction-form"
            );


        if (!form) {
            return;
        }


        const textarea =
            document.getElementById(
                "email-text"
            );


        const predictButton =
            document.getElementById(
                "predict-button"
            );


        const clearButton =
            document.getElementById(
                "clear-button"
            );


        const result =
            document.getElementById(
                "prediction-result"
            );


        const resultText =
            document.getElementById(
                "result-text"
            );


        const confidenceText =
            document.getElementById(
                "confidence-text"
            );


        const resultIcon =
            document.getElementById(
                "result-icon"
            );


        // ==========================================
        // CSRF TOKEN
        // ==========================================

        function getCookie(name) {

            let cookieValue = null;


            if (
                document.cookie &&
                document.cookie !== ""
            ) {

                const cookies =
                    document.cookie.split(";");


                for (
                    let cookie of cookies
                ) {

                    cookie =
                        cookie.trim();


                    if (
                        cookie.substring(
                            0,
                            name.length + 1
                        ) ===
                        name + "="
                    ) {

                        cookieValue =
                            decodeURIComponent(
                                cookie.substring(
                                    name.length + 1
                                )
                            );

                        break;
                    }
                }
            }


            return cookieValue;
        }


        // ==========================================
        // SUBMIT
        // ==========================================

        form.addEventListener(
            "submit",
            async function (event) {

                event.preventDefault();


                const emailText =
                    textarea.value.trim();


                if (!emailText) {

                    alert(
                        "Please enter an email message."
                    );

                    return;
                }


                predictButton.disabled =
                    true;


                predictButton.innerHTML =
                    "⏳ Analyzing...";


                const formData =
                    new FormData();


                formData.append(
                    "email_text",
                    emailText
                );


                try {

                    const response =
                        await fetch(
                            "/predict/",
                            {
                                method: "POST",

                                headers: {
                                    "X-CSRFToken":
                                        getCookie(
                                            "csrftoken"
                                        )
                                },

                                body: formData
                            }
                        );


                    const data =
                        await response.json();


                    if (!data.success) {

                        alert(
                            data.message ||
                            "Prediction failed."
                        );

                        return;
                    }


                    result.classList.remove(
                        "hidden",
                        "spam",
                        "safe"
                    );


                    const prediction =
                        data.prediction
                        .toLowerCase();


                    if (
                        prediction === "spam"
                    ) {

                        result.classList.add(
                            "spam"
                        );


                        resultText.textContent =
                            "Spam";


                        resultIcon.textContent =
                            "!";

                    } else {

                        result.classList.add(
                            "safe"
                        );


                        resultText.textContent =
                            "Not Spam";


                        resultIcon.textContent =
                            "✓";
                    }


                    if (
                        data.confidence !== null &&
                        data.confidence !== undefined
                    ) {

                        confidenceText.textContent =
                            "Confidence: "
                            + data.confidence
                            + "%";

                    } else {

                        confidenceText.textContent =
                            "Confidence unavailable";
                    }


                    result.scrollIntoView({
                        behavior: "smooth",
                        block: "center"
                    });


                } catch (error) {

                    console.error(
                        error
                    );


                    alert(
                        "Unable to connect to the Django server."
                    );

                } finally {

                    predictButton.disabled =
                        false;


                    predictButton.innerHTML =
                        "🔍 Analyze Email";
                }

            }
        );


        // ==========================================
        // CLEAR
        // ==========================================

        if (clearButton) {

            clearButton.addEventListener(
                "click",
                function () {

                    textarea.value = "";


                    result.classList.add(
                        "hidden"
                    );


                    textarea.focus();

                }
            );

        }

    }
);