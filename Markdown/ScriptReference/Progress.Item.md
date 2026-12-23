---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.html"
source_sha256: 52b751af5bf1498c792c531125c5bd3bb7378f93cbe8de0359191c26825cdaa1
---

# Item

class in
UnityEditor

## Declaration

```csharp

```

### Description

A data structure that provides information about a progress indicator.

### Properties

| Property | Description |
| --- | --- |
| [cancellable](Progress.Item-cancellable.md) | Returns true if the progress indicator's associated event can be canceled. |
| [currentStep](Progress.Item-currentStep.md) | Returns the current step for this progress indicator. |
| [description](Progress.Item-description.md) | Returns the progress indicator's description. |
| [elapsedTime](Progress.Item-elapsedTime.md) | Returns the number of seconds that the progress indicator has been running for. |
| [endTime](Progress.Item-endTime.md) | Returns the time when the progress indicator ended. |
| [exists](Progress.Item-exists.md) | Checks whether the progress indicator exists. |
| [finished](Progress.Item-finished.md) | Returns true if the progress indicator is finished, but not removed. |
| [id](Progress.Item-id.md) | Returns the progress indicator's unique identifier. |
| [indefinite](Progress.Item-indefinite.md) | Returns true if the progress indicator is indefinite. |
| [name](Progress.Item-name.md) | Returns the progress indicator's name. |
| [options](Progress.Item-options.md) | Returns the option flags used to start the progress indicator. |
| [parentId](Progress.Item-parentId.md) | Returns the unique ID of the progress indicator's parent, or -1 if the progress indicator is not a child of another progress indicator. |
| [pausable](Progress.Item-pausable.md) | Returns true if the progress indicator's task can be paused. |
| [paused](Progress.Item-paused.md) | Returns true if the progress indicator is paused. |
| [priority](Progress.Item-priority.md) | Returns the progress indicator's priority. |
| [progress](Progress.Item-progress.md) | Returns the progress value of a progress indicator's associated task. |
| [remainingTime](Progress.Item-remainingTime.md) | Returns this progress indicator's remaining time to completion. |
| [responding](Progress.Item-responding.md) | Returns true if progress is ongoing, false if the progress indicator has not received any progress report for more than 5 seconds. |
| [running](Progress.Item-running.md) | Returns true if the progress indicator is running and active. |
| [startTime](Progress.Item-startTime.md) | Returns the time when the progress indicator started. |
| [status](Progress.Item-status.md) | Returns the progress indicator's status. |
| [stepLabel](Progress.Item-stepLabel.md) | Returns the label that displays the progress indicator's steps. |
| [timeDisplayMode](Progress.Item-timeDisplayMode.md) | Returns the progress indicator's time display mode. |
| [totalSteps](Progress.Item-totalSteps.md) | Returns the total number of steps, from start to finish, for this progress indicator. |
| [updateTime](Progress.Item-updateTime.md) | Returns the last time the progress indicator was updated. |

### Public Methods

| Method | Description |
| --- | --- |
| [Cancel](Progress.Item.Cancel.md) | Cancels a running progress indicator. |
| [ClearRemainingTime](Progress.Item.ClearRemainingTime.md) | Resets the computation of the progress indicator's remaining time. |
| [Finish](Progress.Item.Finish.md) | Marks the progress indicator as finished. |
| [Pause](Progress.Item.Pause.md) | Pauses a running progress indicator. |
| [RegisterCancelCallback](Progress.Item.RegisterCancelCallback.md) | Registers a callback that is called when the user cancels a running progress indicator's associated task. |
| [RegisterPauseCallback](Progress.Item.RegisterPauseCallback.md) | Registers a callback that is called when a user pauses a running progress indicator's task. |
| [Remove](Progress.Item.Remove.md) | Finishes and removes an active progress indicator. |
| [Report](Progress.Item.Report.md) | Reports the progress indicator's current status. |
| [Resume](Progress.Item.Resume.md) | Resumes a paused progress indicator. |
| [SetDescription](Progress.Item.SetDescription.md) | Sets the progress indicator's description. To clear the description pass null. |
| [SetPriority](Progress.Item.SetPriority.md) | Sets the progress indicator's priority. |
| [SetRemainingTime](Progress.Item.SetRemainingTime.md) | Sets the progress indicator's remaining time, in seconds. |
| [SetStepLabel](Progress.Item.SetStepLabel.md) | Sets the label that displays the progress indicator's steps. |
| [SetTimeDisplayMode](Progress.Item.SetTimeDisplayMode.md) | Set a progress indicator's time display mode. |
| [UnregisterCancelCallback](Progress.Item.UnregisterCancelCallback.md) | Unregisters a previously registered progress cancellation callback. |
| [UnregisterPauseCallback](Progress.Item.UnregisterPauseCallback.md) | Unregisters a previously registered progress pause callback. |
