---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-activeInstanceID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-activeInstanceID.html"
source_sha256: 6754348fcc42d2e5934ba0697a42e31e3e81189bdb58a23f26abd9053e18f788
---

**Method group is Obsolete**

# [Selection](Selection.md).activeInstanceID

## Declaration

```csharp
Obsolete 

public static int activeInstanceID;
```

### Description

Returns the instanceID of the actual object selection. Includes Prefabs, non-modifiable objects.

When working with objects that are primarily in a Scene, it is strongly recommended to use [Selection.activeTransform](Selection-activeTransform.md) instead.
