---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationRecognizer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationRecognizer-ctor.html"
source_sha256: 33b82f840d49968499ce38e0a4e588f9f714f95d498b4d41cd2bd98b7fb1d465
---

# DictationRecognizer Constructor

## Declaration

```csharp
public DictationRecognizer();
```

## Declaration

```csharp
public DictationRecognizer(Windows.Speech.ConfidenceLevel confidenceLevel);
```

## Declaration

```csharp
public DictationRecognizer(Windows.Speech.DictationTopicConstraint topic);
```

## Declaration

```csharp
public DictationRecognizer(Windows.Speech.ConfidenceLevel minimumConfidence,
Windows.Speech.DictationTopicConstraint topic);
```

### Parameters

| Parameter | Description |
| --- | --- |
| minimumConfidence | The confidence level at which the recognizer will begin accepting phrases. |
| topic | The dictation topic that this dictation recognizer should optimize its recognition for. |

### Description

Create a DictationRecognizer with the specified minimum confidence and dictation topic constraint. Phrases under the specified minimum level will be ignored.

Default confidence level is Medium.
Default dictation topic constraint is Dictation.
