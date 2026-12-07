from swarm import Agent, Swarm

client = Swarm()


def transfer_to_billing():
    return billing_agent


billing_agent = Agent(name="Billing", instructions="Answer fare and refund questions.")
triage_agent = Agent(
    name="Triage",
    instructions="Route the rider to billing for anything about money.",
    functions=[transfer_to_billing],
)

if __name__ == "__main__":
    response = client.run(agent=triage_agent, messages=[{"role": "user", "content": "I was overcharged"}])
    print(response.messages[-1]["content"])
