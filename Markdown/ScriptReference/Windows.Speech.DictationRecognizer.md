---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationRecognizer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationRecognizer.html"
source_sha256: 26f7f389d5c2a0cb19fe1cd19f736b0ea686e15a9cc1b39148c078f18de63a93
---

# DictationRecognizer

class in
UnityEngine.Windows.Speech

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

DictationRecognizer listens to speech input and attempts to determine what phrase was uttered.

Users can register and listen for hypothesis and phrase completed events. Start() and Stop() methods respectively enable and disable dictation recognition. Once done with the recognizer, it must be disposed using Dispose() method to release the resources it uses. It will release these resources automatically during garbage collection at an additional performance cost if they are not released prior to that.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.Windows.Speech;

public class DictationScript : MonoBehaviour
{
    [SerializeField]
    private Text m_Hypotheses;

    [SerializeField]
    private Text m_Recognitions;

    private DictationRecognizer m_DictationRecognizer;

    void Start()
    {
        m_DictationRecognizer = new DictationRecognizer();

        m_DictationRecognizer.DictationResult += (text, confidence) =>
        {
            Debug.LogFormat("Dictation result: {0}", text);
            m_Recognitions.text += text + "\n";
        };

        m_DictationRecognizer.DictationHypothesis += (text) =>
        {
            Debug.LogFormat("Dictation hypothesis: {0}", text);
            m_Hypotheses.text += text;
        };

        m_DictationRecognizer.DictationComplete += (completionCause) =>
        {
            if (completionCause != DictationCompletionCause.Complete)
                Debug.LogErrorFormat("Dictation completed unsuccessfully: {0}.", completionCause);
        };

        m_DictationRecognizer.DictationError += (error, hresult) =>
        {
            Debug.LogErrorFormat("Dictation error: {0}; HResult = {1}.", error, hresult);
        };

        m_DictationRecognizer.Start();
    }
}
```

Dictation recognizer is currently functional only on Windows 10, and requires that dictation is permitted in the user's Speech privacy policy (Settings->Privacy->Speech, inking & typing). If dictation is not enabled, DictationRecognizer will fail on [Start](Windows.Speech.DictationRecognizer.Start.md). Developers can handle this failure in an app-specific way by providing a [DictationError](Windows.Speech.DictationRecognizer.DictationError.md) delegate and testing for SPERR\_SPEECH\_PRIVACY\_POLICY\_NOT\_ACCEPTED (0x80045509).

### Properties

| Property | Description |
| --- | --- |
| [AutoSilenceTimeoutSeconds](Windows.Speech.DictationRecognizer.AutoSilenceTimeoutSeconds.md) | The time length in seconds before dictation recognizer session ends due to lack of audio input. |
| [InitialSilenceTimeoutSeconds](Windows.Speech.DictationRecognizer.InitialSilenceTimeoutSeconds.md) | The time length in seconds before dictation recognizer session ends due to lack of audio input in case there was no audio heard in the current session. |
| [Status](Windows.Speech.DictationRecognizer.Status.md) | Indicates the status of dictation recognizer. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DictationRecognizer](Windows.Speech.DictationRecognizer-ctor.md) | Create a DictationRecognizer with the specified minimum confidence and dictation topic constraint. Phrases under the specified minimum level will be ignored. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Windows.Speech.DictationRecognizer.Dispose.md) | Disposes the resources this dictation recognizer uses. |
| [Start](Windows.Speech.DictationRecognizer.Start.md) | Starts the dictation recognization session. Dictation recognizer can only be started if PhraseRecognitionSystem is not running. |
| [Stop](Windows.Speech.DictationRecognizer.Stop.md) | Stops the dictation recognization session. |

### Events

| Event | Description |
| --- | --- |
| [DictationComplete](Windows.Speech.DictationRecognizer.DictationComplete.md) | Event that is triggered when the recognizer session completes. |
| [DictationError](Windows.Speech.DictationRecognizer.DictationError.md) | Event that is triggered when the recognizer session encouters an error. |
| [DictationHypothesis](Windows.Speech.DictationRecognizer.DictationHypothesis.md) | Event that is triggered when the recognizer changes its hypothesis for the current fragment. |
| [DictationResult](Windows.Speech.DictationRecognizer.DictationResult.md) | Event indicating a phrase has been recognized with the specified confidence level. |

### Delegates

| Delegate | Description |
| --- | --- |
| [DictationCompletedDelegate](Windows.Speech.DictationRecognizer.DictationCompletedDelegate.md) | Delegate for DictationComplete event. |
| [DictationErrorHandler](Windows.Speech.DictationRecognizer.DictationErrorHandler.md) | Delegate for DictationError event. |
| [DictationHypothesisDelegate](Windows.Speech.DictationRecognizer.DictationHypothesisDelegate.md) | Callback indicating a hypothesis change event. You should register with DictationHypothesis event. |
| [DictationResultDelegate](Windows.Speech.DictationRecognizer.DictationResultDelegate.md) | Callback indicating a phrase has been recognized with the specified confidence level. You should register with DictationResult event. |
