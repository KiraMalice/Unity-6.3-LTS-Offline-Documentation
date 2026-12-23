---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationRecognizer.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationRecognizer.Start.html"
source_sha256: 0aa59355f67727ec711e38de9251f4cc657f0b34b0bc3b757d2c369f6c7da363
---

# [DictationRecognizer](Windows.Speech.DictationRecognizer.md).Start

## Declaration

```csharp
public void Start();
```

### Description

Starts the dictation recognization session. Dictation recognizer can only be started if PhraseRecognitionSystem is not running.

DictationRecognizer requires that dictation is permitted in the user's Speech privacy policy (Settings->Privacy->Speech, inking & typing). If dictation is not enabled, DictationRecognizer will fail on [Start](Windows.Speech.DictationRecognizer.Start.md). Developers can handle this failure in an app-specific way by providing a [DictationError](Windows.Speech.DictationRecognizer.DictationError.md) delegate and testing for SPERR\_SPEECH\_PRIVACY\_POLICY\_NOT\_ACCEPTED (0x80045509).
