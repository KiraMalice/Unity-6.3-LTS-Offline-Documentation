---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.KeywordRecognizer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.KeywordRecognizer-ctor.html"
source_sha256: 39f5ba7dd3c8f3e598997b33209d4e07fd0666bc5c1c100fa7e5dfa2cea0dcd1
---

# KeywordRecognizer Constructor

## Declaration

```csharp
public KeywordRecognizer(string[] keywords);
```

## Declaration

```csharp
public KeywordRecognizer(string[] keywords,
Windows.Speech.ConfidenceLevel minimumConfidence);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keywords | The keywords that the recognizer will listen to. |
| minimumConfidence | The minimum confidence level of speech recognition that the recognizer will accept. |

### Description

Create a KeywordRecognizer which listens to specified keywords with the specified minimum confidence. Phrases under the specified minimum level will be ignored.

If no minimum confidence level is specified, then the confidence level is assumed to be Medium.
