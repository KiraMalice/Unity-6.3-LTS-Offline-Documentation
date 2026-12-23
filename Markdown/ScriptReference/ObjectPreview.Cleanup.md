---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectPreview.Cleanup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectPreview.Cleanup.html"
source_sha256: 8e9d5a86d1a110908e411abb93ec08639e3628e75b059383b24bcb5c6d8c425b
---

# [ObjectPreview](ObjectPreview.md).Cleanup

## Declaration

```csharp
public void Cleanup();
```

### Description

Use this function to release resources allocated by the ObjectPreview implementation.

When overriding this function be sure to include a base.Cleanup to avoid errors.
