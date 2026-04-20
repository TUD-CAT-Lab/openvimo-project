from covfee import HIT, CovfeeApp, Project, tasks


meeting_task = tasks.VideocallTaskSpec(
    name="Videocall",
    serverRecording={
        "hasAudio": True,
        "hasVideo": True,
        "outputMode": "INDIVIDUAL",
    },
)

meeting_hit = HIT("Meeting room")
meeting_hit.add_journey(nodes=[meeting_task])

consent_form = {
    "name": "Consent",
    "content": {"type": "link", "url": "$$www$$/consent.md"},
    "form": {
        "fields": [
            {
                "name": "name",
                "label": "Full name:",
                "required": True,
                "input": {"inputType": "Input"},
            },
            {
                "name": "consent",
                "label": "To proceed, you must expressly provide consent per the terms above.",
                "required": True,
                "input": {
                    "inputType": "Checkbox.Group",
                    "options": [
                        {
                            "label": "I consent to the sharing of my personal data.",
                            "value": "yes",
                        }
                    ],
                },
            },
        ]
    },
}

instructions_form = {
    "name": "Instructions",
    "prerequisite": True,
    "content": {"type": "link", "url": "$$www$$/instructions.md"},
    "form": {
        "fields": [
            {
                "name": "agreement",
                "label": "To proceed, you must expressly agree to the provided instructions.",
                "required": True,
                "input": {
                    "inputType": "Checkbox.Group",
                    "options": [
                        {
                            "label": "I agree with the provided instructions.",
                            "value": "yes",
                        }
                    ],
                },
            }
        ]
    },
}

videocall_spec = {
    "name": "Videocall",
    "wait_for_ready": True,
    "countdown": 10,
    "timer": 600,
    "serverRecording": {
        "hasAudio": True,
        "hasVideo": True,
        "outputMode": "INDIVIDUAL",
    },
}

final_survey = {
    "name": "Final Survey",
    "form": {
        "fields": [
            {
                "name": "enjoyment",
                "label": "Did you enjoy your interaction?",
                "required": True,
                "input": {
                    "inputType": "Radio.Group",
                    "options": ["Yes", "No"],
                },
            },
            {
                "name": "feedback",
                "label": "Any comments about the interaction?",
                "input": {"inputType": "Input.TextArea"},
            },
        ]
    },
}

journey_1_consent = tasks.InstructionsTaskSpec(**consent_form)
journey_1_instructions = tasks.InstructionsTaskSpec(**instructions_form)
journey_1_final = tasks.QuestionnaireTaskSpec(**final_survey)

journey_2_consent = tasks.InstructionsTaskSpec(**consent_form)
journey_2_instructions = tasks.InstructionsTaskSpec(**instructions_form)
journey_2_final = tasks.QuestionnaireTaskSpec(**final_survey)

shared_videocall = tasks.VideocallTaskSpec(**videocall_spec)

dyadic_hit = HIT("Dyadic videocall")
dyadic_hit.add_journey(
    nodes=[journey_1_consent, journey_1_instructions, shared_videocall, journey_1_final]
)
dyadic_hit.add_journey(
    nodes=[journey_2_consent, journey_2_instructions, shared_videocall, journey_2_final]
)

projects = [
    Project(
        "My OpenVIMO Project",
        email="example@example.com",
        hits=[meeting_hit, dyadic_hit],
    )
]
app = CovfeeApp(projects)
