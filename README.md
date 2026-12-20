# AI Journey

I am Chamari Abesinghe, learning to design, build and secure private AI agents for healthcare operations. This repository is my working portfolio for hands-on work. I add to it as I improving my knowledge and skills. Every project here is built for Lakeside Family Clinic, a fictional clinic, and all data in this repository is synthetic: no real patients, staff or confidential information appear anywhere.

## Contact 
linkedin github

# P1:Patient Message Triage(Lakeside Familly Clinic)

## Problem
Front-desk staff at a small clinic read every patient-portal message by hand, so urgent ones can wait in the queue behind billing questions. This workflow sorts each message by type and urgency, sends possible emergencies to a nurse right away, and drafts routine replies for staff to check.

## How it Works
Workflow canvas
- Form trigger: staff paste a message and a patient alias.
- Classify: a local model(gemma4:12b through ollama) returns category, urgency, a short summery and a review flag, held to a fixed JSON schema.
- If urgency is emergency: a fixed safety message("call 911 now") is shown and the message is routed to a nurse. No AI-written text on this path.
- Otherwise: a second model call drafts a reply of 3 sentences or fewer, with no medical advice, routed to the front desk.
- Result page: shows categary, urgency, route and draft. Every run is kept in n8n's execution log.

## How it run it
1. Install Docker Desktop and ollama, then run `olllama pull gamma4:12b`.
2. Start n8n:
```docker volume create n8n_data
docker run -d --name n8n --restart unless-stopped -p 127.0.0.1:5678:5678 -e GENERIC_TIMEZONE="American/New_York" -e TZ="America/New_York" -e N8N_ENFORCE_SETTINGS_FILE_PERMISSION=true -v n8n_data:/home/node/.n8n n8nio/n8n
```
3. Open `http://localhost:5678`, then go to **Create workflow ->...-> Import from file** and choose `workflow.json`.
4. Create an Ollama credential with Base URL `http://host.docker.internal:11434` and select it in both Ollama Chat Model nodes.
5. Click **Execute workflow** and submit a message in the form.

## Results
Tested 15 synthetic messages(3 each:appointments, refill, billing, clinical question, emergency)

| Measure | Results|
|:---| ---:|
| Accuracy(Category and urgency both correct) | 14/15 |
| Emergencies flagged as emergency | 3/3 |
| Average time per message | 13.492 seconds

## Privecy and Safety
- Runs entirely on one laptop.The model is local and no message leaves the machine.
- n8n listens on 127.0.0.1 only, so it can't be reach from other devices.
- All data is synthetic. No real patient information was used.
- Outputs are drafts for staff to check. Nothing is sent to patients automatically.
- Emergency wording is fixed text, never generated.

## Limitations
- Not approved for real patient data. It would need a HIPPAA review, access controls and a business associate agreement first.
- Single user, with no login beyond the n8n owner account.
- Tested on 15 messages only.This is not a formal evaluation.
- The model can still misjudge urgency. A person must review every result.







