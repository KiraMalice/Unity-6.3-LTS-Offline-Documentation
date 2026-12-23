---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.CompletionAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.CompletionAction.html"
source_sha256: c6698edd263f430f119a089bdbad2e57554b7f917db1a72ff63b8a1d81fae28d
---

# CompletionAction

enumeration

## Declaration

```csharp

```

### Description

Different actions a version control task can do upon completion.

### Properties

| Property | Description |
| --- | --- |
| [UpdatePendingWindow](VersionControl.CompletionAction.UpdatePendingWindow.md) | Update the list of pending changes when a task completes. |
| [OnChangeContentsPendingWindow](VersionControl.CompletionAction.OnChangeContentsPendingWindow.md) | Update the content of a pending changeset with the result of the task upon completion. |
| [OnIncomingPendingWindow](VersionControl.CompletionAction.OnIncomingPendingWindow.md) | Update incoming changes window with the result of the task upon completion. |
| [OnChangeSetsPendingWindow](VersionControl.CompletionAction.OnChangeSetsPendingWindow.md) | Update the pending changesets with the result of the task upon completion. |
| [OnGotLatestPendingWindow](VersionControl.CompletionAction.OnGotLatestPendingWindow.md) | Refreshes the incoming and pensing changes window upon task completion. |
| [OnSubmittedChangeWindow](VersionControl.CompletionAction.OnSubmittedChangeWindow.md) | Refresh the submit window with the result of the task upon completion. |
| [OnAddedChangeWindow](VersionControl.CompletionAction.OnAddedChangeWindow.md) | Refresh windows upon task completion. |
| [OnCheckoutCompleted](VersionControl.CompletionAction.OnCheckoutCompleted.md) | Show or update the checkout failure window. |
