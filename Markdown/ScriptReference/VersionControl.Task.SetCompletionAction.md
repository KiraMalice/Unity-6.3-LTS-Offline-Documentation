---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Task.SetCompletionAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Task.SetCompletionAction.html"
source_sha256: 14ae9132b7c6b5a29be2b4c56c8f02b317e78c754d610b0d242e05d0ef80011b
---

# [Task](VersionControl.Task.md).SetCompletionAction

## Declaration

```csharp
public void SetCompletionAction(VersionControl.CompletionAction action);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | Which completion action to perform. |

### Description

Upon completion of a task a completion task will be performed if it is set.

This method can be used to update Version Control window after tasks that modify changesets.
