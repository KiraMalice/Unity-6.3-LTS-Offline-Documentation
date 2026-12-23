---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.GrammarRecognizer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.GrammarRecognizer-ctor.html"
source_sha256: 0372170619134bb3840875e3d078592bd78355110bcfcd8b19fee10d3a755811
---

# GrammarRecognizer Constructor

## Declaration

```csharp
public GrammarRecognizer(string grammarFilePath);
```

## Declaration

```csharp
public GrammarRecognizer(string grammarFilePath,
Windows.Speech.ConfidenceLevel minimumConfidence);
```

### Parameters

| Parameter | Description |
| --- | --- |
| grammarFilePath | Path of the grammar file. |
| minimumConfidence | The confidence level at which the recognizer will begin accepting phrases. |

### Description

Creates a grammar recognizer using specified file path and minimum confidence.

Note: only one grammar recognizer can be created at a time with the same grammar file.
