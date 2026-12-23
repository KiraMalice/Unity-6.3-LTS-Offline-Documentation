---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles-matrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles-matrix.html"
source_sha256: 70a56d93fb73ef7ca6f66939505739a4a62aa7716ac7e94cba0721aca7c1884b
---

# [Handles](Handles.md).matrix

## Declaration

```csharp
public static Matrix4x4 matrix;
```

### Description

Matrix for all handle operations. This is used by functions in [HandleUtility](HandleUtility.md) and [Handles](Handles.md) to transform controls.

To make all Handle routines work in the local coordinate space of a GameObject, set this to [Transform.localToWorldMatrix](Transform-localToWorldMatrix.md).  
  
The handles matrix is reset to identity at the end of every frame. It is considered best practice to store and restore the state of this matrix during use. See [DrawingScope](Handles.DrawingScope.md) for a convenient means of preserving handle global state.
