---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedObject.SetIsDifferentCacheDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedObject.SetIsDifferentCacheDirty.html"
source_sha256: c355cb7ef90e36154c4c45e7f126551052cd29920b26d4287920ffb6e778029c
---

# [SerializedObject](SerializedObject.md).SetIsDifferentCacheDirty

## Declaration

```csharp
public void SetIsDifferentCacheDirty();
```

### Description

Update `hasMultipleDifferentValues` cache on the next /Update()/ call.

Normally, you should not need to call this, as the SerializedProperty setters take care of this.
However, when you change an object bypassing the SerializedProperty class, you will need to manually call this
to force the difference cache to be updated.
