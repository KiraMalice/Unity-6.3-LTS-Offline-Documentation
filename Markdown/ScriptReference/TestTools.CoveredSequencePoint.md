---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TestTools.CoveredSequencePoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TestTools.CoveredSequencePoint.html"
source_sha256: 5b58d52a18479cc88029435b5728363af6867f1fa18a71aab33050e1522a516e
---

# CoveredSequencePoint

struct in
UnityEngine.TestTools

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes a covered sequence point used by [Coverage](TestTools.Coverage.md). For an example of typical usage, see [Coverage.GetSequencePointsFor](TestTools.Coverage.GetSequencePointsFor.md).

### Properties

| Property | Description |
| --- | --- |
| [column](TestTools.CoveredSequencePoint-column.md) | The column number of the line of the file that contains the sequence point. |
| [filename](TestTools.CoveredSequencePoint-filename.md) | The name of the file that contains the sequence point. |
| [hitCount](TestTools.CoveredSequencePoint-hitCount.md) | The number of times the sequence point has been visited. |
| [ilOffset](TestTools.CoveredSequencePoint-ilOffset.md) | The offset in bytes from the start of the method to the first Intermediate Language instruction of this sequence point. |
| [line](TestTools.CoveredSequencePoint-line.md) | The line number of the file that contains the sequence point. |
| [method](TestTools.CoveredSequencePoint-method.md) | The method covered by the sequence point. |
