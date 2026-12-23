---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.SlideMovement-maxIterations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.SlideMovement-maxIterations.html"
source_sha256: dc679f2c5fe752ca6094da6c653a1d2fdab00767f4c06d15ab499eb2bdb3aec5
---

# [Rigidbody2D.SlideMovement](Rigidbody2D.SlideMovement.md).maxIterations

## Declaration

```csharp
public int maxIterations;
```

### Description

Controls the maximum number of iterations to perform when determining how a [Rigidbody2D](Rigidbody2D.md) will slide.

When a [Rigidbody2D.Slide](Rigidbody2D.Slide.md) occurs, each contact that is detected is counted as an interation. An attempt will be made to change direction in a new iteration only if the number of iterations hasn't yet reached the maximum number of iterations allowed.  
  
Additional resources: [Rigidbody2D.Slide](Rigidbody2D.Slide.md) and [SlideResults](Rigidbody2D.SlideResults.md).
