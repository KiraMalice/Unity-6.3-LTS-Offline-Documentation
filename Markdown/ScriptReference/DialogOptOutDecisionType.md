---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DialogOptOutDecisionType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DialogOptOutDecisionType.html"
source_sha256: d965735a675ff7458528341c0d0efc07e4acec960bc63348c3f3c1606f16a496
---

# DialogOptOutDecisionType

enumeration

## Declaration

```csharp

```

### Description

Gives the user the option to stop the dialog box appearing again. This decision applies to the current user only.

If a decision is set for both [ForThisSession](DialogOptOutDecisionType.ForThisSession.md) and [ForThisUser](DialogOptOutDecisionType.ForThisUser.md), Unity uses the decision for [ForThisUser](DialogOptOutDecisionType.ForThisUser.md). Note that [ForThisMachine](DialogOptOutDecisionType.ForThisMachine.md) is for backwards compatibility only, use [ForThisUser](DialogOptOutDecisionType.ForThisUser.md) instead.  
  
Users can reset their choices by clicking the reset button in Editor Preferences.

### Properties

| Property | Description |
| --- | --- |
| [ForThisSession](DialogOptOutDecisionType.ForThisSession.md) | Gives the user the option to stop the dialog box appearing again. This decision affects the current user for the duration of the current Editor session. |
| [ForThisUser](DialogOptOutDecisionType.ForThisUser.md) | Gives the user the option to stop the dialog box appearing again. This decision affects the current user only. |
| [ForThisMachine](DialogOptOutDecisionType.ForThisMachine.md) | Gives the user the option to stop the dialog box appearing again. This decision affects the current user on the current machine. |
