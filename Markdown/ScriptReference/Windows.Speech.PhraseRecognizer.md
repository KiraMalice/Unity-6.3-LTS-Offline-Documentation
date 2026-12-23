---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.PhraseRecognizer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.PhraseRecognizer.html"
source_sha256: 42cdb17ffb20c5978f5acd682f5e61db5a620ca0ab3d5fef70a1d28d9dbc74e9
---

# PhraseRecognizer

class in
UnityEngine.Windows.Speech

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A common base class for both keyword recognizer and grammar recognizer.

Phrase recognizer is the smallest speech recognition unit that can be individually started and stopped. Typically, you should create all your phrase recognizers at the start of the Scene, and the start and stop them on demand as needed.

### Properties

| Property | Description |
| --- | --- |
| [IsRunning](Windows.Speech.PhraseRecognizer.IsRunning.md) | Tells whether the phrase recognizer is listening for phrases. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Windows.Speech.PhraseRecognizer.Dispose.md) | Disposes the resources used by phrase recognizer. |
| [Start](Windows.Speech.PhraseRecognizer.Start.md) | Makes the phrase recognizer start listening to phrases. |
| [Stop](Windows.Speech.PhraseRecognizer.Stop.md) | Stops the phrase recognizer from listening to phrases. |

### Events

| Event | Description |
| --- | --- |
| [OnPhraseRecognized](Windows.Speech.PhraseRecognizer.OnPhraseRecognized.md) | Event that gets fired when the phrase recognizer recognizes a phrase. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PhraseRecognizedDelegate](Windows.Speech.PhraseRecognizer.PhraseRecognizedDelegate.md) | Delegate for OnPhraseRecognized event. |
