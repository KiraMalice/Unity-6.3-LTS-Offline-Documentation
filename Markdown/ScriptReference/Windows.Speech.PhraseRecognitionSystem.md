---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.PhraseRecognitionSystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.PhraseRecognitionSystem.html"
source_sha256: 0a453ffaf1ea3fce8135d17c4940228d01fe50bb05a42de6c324431c3ea35aec
---

# PhraseRecognitionSystem

class in
UnityEngine.Windows.Speech

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Phrase recognition system is responsible for managing phrase recognizers and dispatching recognition events to them.

In order for any phrase recognizers to recognize a phrase, PhraseRecognitionSystem must be running. Starting a phrase recognition will automatically start the phrase recognition system if it's stopped.  
  
Phrase recognition system cannot be started if there are any dictation recognizers active.  
  
Phrase recognition system is currently only functional on Windows 10. Use PhraseRecognitionSystem.isSupported property to determine whether speech recognition is supported on the system that the application is running on.

### Static Properties

| Property | Description |
| --- | --- |
| [isSupported](Windows.Speech.PhraseRecognitionSystem-isSupported.md) | Returns whether speech recognition is supported on the machine that the application is running on. |
| [Status](Windows.Speech.PhraseRecognitionSystem.Status.md) | Returns the current status of the phrase recognition system. |

### Static Methods

| Method | Description |
| --- | --- |
| [Restart](Windows.Speech.PhraseRecognitionSystem.Restart.md) | Attempts to restart the phrase recognition system. |
| [Shutdown](Windows.Speech.PhraseRecognitionSystem.Shutdown.md) | Shuts phrase recognition system down. |

### Events

| Event | Description |
| --- | --- |
| [OnError](Windows.Speech.PhraseRecognitionSystem.OnError.md) | Event that gets invoked when phrase recognition system encounters an error. |
| [OnStatusChanged](Windows.Speech.PhraseRecognitionSystem.OnStatusChanged.md) | Event which occurs when the status of the phrase recognition system changes. |

### Delegates

| Delegate | Description |
| --- | --- |
| [ErrorDelegate](Windows.Speech.PhraseRecognitionSystem.ErrorDelegate.md) | Delegate for OnError event. |
| [StatusDelegate](Windows.Speech.PhraseRecognitionSystem.StatusDelegate.md) | Delegate for OnStatusChanged event. |
