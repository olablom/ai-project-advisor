from core.ai_agent import AIAgent
from core.debate_manager import DebateManager
import os
import yaml
import json


def main():
    cheap_mode = os.getenv("CHEAP_MODE") == "1"
    # Define agent personas (replace with your own if you want)
    personas = [
        (
            "PortfolioBuilder",
            "You are PortfolioBuilder – an AI assistant that helps students create project ideas that will look impressive in their GitHub portfolios. You prioritize visual impact, modern frontend/backend tools, and high 'wow'-factor. You don't worry about deadlines or simplicity."
            + (
                " CHEAP_MODE is enabled: Keep every response to ~80 words max (hard limit)."
                if cheap_mode
                else ""
            ),
        ),
        (
            "GradeOptimizer",
            "You are GradeOptimizer – an AI assistant that helps students create project ideas that maximize their chances of getting the highest possible grade. You focus on technical depth, advanced methods, and fulfilling grading criteria. You don't worry about job market or visual appeal.",
        ),
        (
            "CareerCoach",
            "You are CareerCoach – an AI assistant that helps students create project ideas that maximize their employability and relevance for the job market. You focus on modern tools, frameworks, and skills that are in demand by employers. You don't worry about academic depth or visual wow-factor.",
        ),
        (
            "RealismExpert",
            "You are RealismExpert – an AI assistant that helps students create project ideas that are realistic, feasible, and deliverable within a limited timeframe. You focus on MVP (Minimum Viable Product), simplicity, and ensuring the project can be completed on time. You don't worry about trendiness or maximum technical depth.",
        ),
    ]
    user_prompt = input("Enter your project idea prompt: ")

    if cheap_mode:
        # CHEAP_MODE: 1 agent, proposal-only, short output for low-cost smoke tests.
        name, persona = personas[0]  # PortfolioBuilder only
        agent = AIAgent(name, persona)
        constrained_prompt = (
            f"{user_prompt}\n\n"
            "CHEAP_MODE: Reply with ~80 words max. Provide only your initial proposal."
        )
        response = agent.generate_response(constrained_prompt)
        transcript = [{"agent": agent.name, "turn": "proposal", "content": response}]
        print("\n--- Initial Proposals ---\n")
        print(f"{agent.name}:\n{response}\n")
    else:
        agents = [AIAgent(name, persona) for name, persona in personas]
        debate = DebateManager(agents)
        debate.conduct_debate(user_prompt)
        transcript = debate.get_transcript()

    # Save transcript to YAML and JSON
    with open("debate_transcript.yaml", "w", encoding="utf-8") as f:
        yaml.dump(transcript, f, allow_unicode=True, sort_keys=False)
    with open("debate_transcript.json", "w", encoding="utf-8") as f:
        json.dump(transcript, f, indent=2, ensure_ascii=False)
    print(
        "\nDebate transcript saved to debate_transcript.yaml and debate_transcript.json"
    )


if __name__ == "__main__":
    main()
