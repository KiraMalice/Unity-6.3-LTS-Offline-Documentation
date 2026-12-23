---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectPreview.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectPreview.Initialize.html"
source_sha256: 9745368c7ab92db25f4b4f3869ce3c0eca7eefaf1f2f14ffbefe15de86cd66fc
---

# [ObjectPreview](ObjectPreview.md).Initialize

## Declaration

```csharp
public void Initialize(Object[] targets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targets | The objects being previewed. |

### Description

Called when the Preview gets created with the objects being previewed.

You can override this function and use this to cache or initialize anything needed by your preview.
