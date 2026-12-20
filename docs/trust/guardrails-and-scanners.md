---
title: "Guardrails and scanners"
description: "A guardrail checks the model against a rule you wrote. A scanner looks for failures. Neither one is the model behaving itself."
---

!!! abstract "You can explain"

    A guardrail checks the model against a rule you wrote. A scanner looks for failures. Neither one is the model behaving itself.

## See it

The model proposes a tool call. NeMo Guardrails can sit on that boundary. NVIDIA's tool-calling rail checks that the call names a tool you declared and that the arguments match the schema you declared. A second rail checks that a tool result you send back belongs to a call the model actually made. The library's description of these checks says they are local, they fail closed, and they do not execute the tool. Your harness executes the tool after the check, or it does not.

garak is NVIDIA's scanner. It probes a model, or a service in front of a model, for known failure classes and writes a report. The report is a list of findings. It is not a proof that the next input is safe.

## Three moves

1. **Check the text on the way in and out.** Input and output rails are configuration and code. A sentence in the prompt that asks the model to be careful is the untrusted-text page, not a rail.
2. **Check the tool call before it runs.** An unknown tool name, or arguments that miss the schema, stops. The draft permission does not include send, delete, or pay. The check is the allow-list, not a second question to the model.
3. **Scan the system you serve.** Run the scanner against the model and the endpoint you actually ship, again after you change them. A report about a different model is a different system.

!!! warning "Where it breaks"

    A rail the model can talk around, because the only control is another prompt, is not the structural check above. Prefer the check that does not ask the model whether it seems fine.

    A scanner with no one assigned to the findings is a document. A finding is a bug until someone closes it or accepts it in writing.

!!! example "Your turn"

    The declared tools include draft-email. They do not include send-email. The model returns a send-email call.

!!! question "Check yourself"

    What does the tool-call rail do, and what does it not do?

??? success "Answers"

    It blocks the call, because send-email is not in the set you declared. It does not send the mail, and it does not ask the model to reconsider. The harness never receives a call it is allowed to run.

## Go further

- [NVIDIA NeMo Guardrails, tool calling](https://docs.nvidia.com/nemo/guardrails/configure-guardrails/guardrail-catalog/tool-calling)
- [garak](https://github.com/NVIDIA/garak)
- [Untrusted text and tool use](untrusted-text-and-tool-use.md)
