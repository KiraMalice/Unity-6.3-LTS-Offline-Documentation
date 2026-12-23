---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Task.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Task.html"
source_sha256: d8e8acf98c77c74f67e98a7c183c97fadcc9379a929f1e057c19896a5c37b17a
---

# Task

class in
UnityEditor.VersionControl

## Declaration

```csharp

```

### Description

A Task describes an instance of a version control operation.

An object of this type allows you to process operations such as [Provider.Checkout](VersionControl.Provider.Checkout.md), [Provider.GetLatest](VersionControl.Provider.GetLatest.md), and [Provider.Submit](VersionControl.Provider.Submit.md). Unity creates this item almost every time you ask [Provider](VersionControl.Provider.md) to perform an action. Task objects, that version control operations return, execute in the background and don't always finish immediately, use [Task.Wait](VersionControl.Task.Wait.md) if you need to wait for them to finish.

### Properties

| Property | Description |
| --- | --- |
| [assetList](VersionControl.Task-assetList.md) | The result of some types of tasks. |
| [changeSets](VersionControl.Task-changeSets.md) | List of changesets returned by some tasks. |
| [description](VersionControl.Task-description.md) | A short description of the current task. |
| [messages](VersionControl.Task-messages.md) | May contain messages from the version control plugins. |
| [progressPct](VersionControl.Task-progressPct.md) | A progress percentage for the current task. |
| [resultCode](VersionControl.Task-resultCode.md) | Some task return result codes, these are stored here. |
| [secondsSpent](VersionControl.Task-secondsSpent.md) | Total time spent in task since the task was started. |
| [success](VersionControl.Task-success.md) | Get whether or not the task was completed succesfully. |
| [text](VersionControl.Task-text.md) | Will contain the result of the Provider.ChangeSetDescription task. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetCompletionAction](VersionControl.Task.SetCompletionAction.md) | Upon completion of a task a completion task will be performed if it is set. |
| [Wait](VersionControl.Task.Wait.md) | A blocking wait for the task to complete. |
