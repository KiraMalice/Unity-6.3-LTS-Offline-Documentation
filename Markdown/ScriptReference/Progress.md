---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.html"
source_sha256: 1734990e598d610f712c2554b728e6b1a5fe1d712629d84b35ee01545d42e4d9
---

# Progress

class in
UnityEditor

## Declaration

```csharp

```

### Description

The Progress utility class reports the progress of asynchronous tasks to Unity.

The Progress utility class can be used to report progress of asynchronous tasks in multiple ways. Here is an example of a task that runs on the [EditorApplication.update](EditorApplication-update.md) loop and reports progress:

```csharp
using System.Collections;
using UnityEditor;

class ProgressReport_EditorUpdate
{
    static IEnumerator s_CurrentEnumerator;

    [MenuItem("Examples/ProgressReport/EditorUpdate")]
    static void RunEditorUpdate()
    {
        if (s_CurrentEnumerator == null)
        {
            s_CurrentEnumerator = RunTaskWithReport();
        }
        EditorApplication.update -= RunTaskOnUpdate;
        EditorApplication.update += RunTaskOnUpdate;
    }

    static void RunTaskOnUpdate()
    {
        if (s_CurrentEnumerator == null)
        {
            return;
        }

        // Execute one step of the task
        var atEnd = !s_CurrentEnumerator.MoveNext();

        // If there is nothing more to do, remove the update callback
        if (atEnd)
        {
            s_CurrentEnumerator = null;
            EditorApplication.update -= RunTaskOnUpdate;
        }
    }

    static IEnumerator RunTaskWithReport()
    {
        // Create a new progress indicator
        int progressId = Progress.Start("Running one task");

        // Report the progress status at anytime
        for (int frame = 0; frame <= 1000; ++frame)
        {
            string description;
            if (frame < 250)
                description = "First part of the task";
            else if (frame < 750)
                description = "Second part of the task";
            else
                description = "Last part of the task";
            Progress.Report(progressId, frame / 1000.0f, description);

            // Do your computation that you want to report progress on
            // ...
            yield return null;
        }

        // The task is finished. Remove the associated progress indicator.
        Progress.Remove(progressId);
    }
}
```

Here is another example of a task that runs on a separate thread and reports progress:

```csharp
using System.Threading;
using System.Threading.Tasks;
using UnityEditor;

class ProgressReport_Threaded
{
    [MenuItem("Examples/ProgressReport/Threaded")]
    static void RunThreaded()
    {
        Task.Run(RunTaskWithReport);
    }

    static void RunTaskWithReport()
    {
        // Create a new progress indicator
        int progressId = Progress.Start("Running one task");

        // Report the progress status at anytime
        for (int frame = 0; frame <= 1000; ++frame)
        {
            string description;
            if (frame < 250)
                description = "First part of the task";
            else if (frame < 750)
                description = "Second part of the task";
            else
                description = "Last part of the task";
            Progress.Report(progressId, frame / 1000.0f, description);

            // Do your computation that you want to report progress on
            ComputeSlowStep();
        }

        // The task is finished. Remove the associated progress indicator.
        Progress.Remove(progressId);
    }

    static void ComputeSlowStep()
    {
        // Simulate a slow computation with a 1 millisecond sleep
        Thread.Sleep(1);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [globalProgress](Progress-globalProgress.md) | Returns the global average progression of all running tasks. |
| [globalRemainingTime](Progress-globalRemainingTime.md) | Returns the maximum time remaining for all running progress indicators. |
| [running](Progress-running.md) | Returns true if there is at least one running progress indicator, false otherwise. |

### Static Methods

| Method | Description |
| --- | --- |
| [Cancel](Progress.Cancel.md) | Cancels a runnning progress indicator, and invokes the cancel callback for the associated task. |
| [ClearRemainingTime](Progress.ClearRemainingTime.md) | Resets the computation of a progress indicator's remaining time. |
| [EnumerateItems](Progress.EnumerateItems.md) | Returns an enumerator to loop over all progress indicators. |
| [Exists](Progress.Exists.md) | Checks whether a progress indicator with the specified ID exists. |
| [Finish](Progress.Finish.md) | Marks the progress indicator as finished. |
| [GetCount](Progress.GetCount.md) | Gets the number of available progress indicators. |
| [GetCountPerStatus](Progress.GetCountPerStatus.md) | For each available status, gets the number of progress indicators with that status. |
| [GetCurrentStep](Progress.GetCurrentStep.md) | Gets the current step for a progress indicator. |
| [GetDescription](Progress.GetDescription.md) | Gets a progress indicator's description. |
| [GetEndDateTime](Progress.GetEndDateTime.md) | Gets the timestamp of when the progress indicator ended. |
| [GetId](Progress.GetId.md) | Finds a progress indicator's unique ID using its index in the set of all available progress indicators. |
| [GetName](Progress.GetName.md) | Gets a progress indicator's name. |
| [GetOptions](Progress.GetOptions.md) | Gets the options that you specified when you started the progress indicator. |
| [GetParentId](Progress.GetParentId.md) | Gets the unique ID of the progress indicator's parent, if any. |
| [GetPriority](Progress.GetPriority.md) | Gets a progress indicator's priority. |
| [GetProgress](Progress.GetProgress.md) | Gets a progress indicator's progress. |
| [GetProgressById](Progress.GetProgressById.md) | Gets information about a progress indicator. |
| [GetRemainingTime](Progress.GetRemainingTime.md) | Gets a progress indicator's remaining time, in seconds. |
| [GetRunningProgressCount](Progress.GetRunningProgressCount.md) | Gets the number of active or running progress indicators. |
| [GetStartDateTime](Progress.GetStartDateTime.md) | Gets the timestamp of when the progress indicator started. |
| [GetStatus](Progress.GetStatus.md) | Gets the progress indicator's status. |
| [GetStepLabel](Progress.GetStepLabel.md) | Gets the label that displays a progress indicator's steps. |
| [GetTimeDisplayMode](Progress.GetTimeDisplayMode.md) | Get a progress indicator's time display mode. |
| [GetTotalSteps](Progress.GetTotalSteps.md) | Gets the total number of steps, from start to finish, for a progress indicator. |
| [GetUpdateDateTime](Progress.GetUpdateDateTime.md) | Gets the time that the progress indicator last changed, or finished. |
| [IsCancellable](Progress.IsCancellable.md) | Indicates whether you can cancel the progress indicator's associated task. |
| [IsPausable](Progress.IsPausable.md) | Indicates whether you can pause the progress indicator's task. |
| [Pause](Progress.Pause.md) | Pauses a runnning progress indicator, and invokes the pause callback for its task. |
| [RegisterCancelCallback](Progress.RegisterCancelCallback.md) | Registers a callback that is called when the user requests to cancel a running progress indicator's associated task. |
| [RegisterPauseCallback](Progress.RegisterPauseCallback.md) | Registers a callback that is called when the user requests to pause or resume a running progress indicator's task. |
| [Remove](Progress.Remove.md) | Finishes and removes an active progress indicator. |
| [Report](Progress.Report.md) | Reports a running progress indicator's current status. |
| [Resume](Progress.Resume.md) | Resumes a paused progress indicator, and invokes the pause callback for the associated task. |
| [SetDescription](Progress.SetDescription.md) | Sets the progress indicator's description. To clear the description pass null. |
| [SetPriority](Progress.SetPriority.md) | Sets a progress indicator's priority. |
| [SetRemainingTime](Progress.SetRemainingTime.md) | Sets the progress indicator's remaining time, in seconds. |
| [SetStepLabel](Progress.SetStepLabel.md) | Sets the label that displays a progress indicator's steps. |
| [SetTimeDisplayMode](Progress.SetTimeDisplayMode.md) | Set a progress indicator's time display mode. |
| [ShowDetails](Progress.ShowDetails.md) | Opens the progress window for background tasks. |
| [Start](Progress.Start.md) | This method starts a new progress indicator. |
| [UnregisterCancelCallback](Progress.UnregisterCancelCallback.md) | Unregisters a previously registered progress cancellation callback. |
| [UnregisterPauseCallback](Progress.UnregisterPauseCallback.md) | Unregisters a previously registered progress pause callback. |

### Events

| Event | Description |
| --- | --- |
| [added](Progress-added.md) | An event raised when a new progress indicator starts. |
| [removed](Progress-removed.md) | An event raised when a progress indicator is removed. |
| [updated](Progress-updated.md) | An event raised when a progress indicator's state updates. |
