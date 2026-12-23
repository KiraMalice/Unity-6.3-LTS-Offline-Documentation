---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomEditor-isFallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomEditor-isFallback.html"
source_sha256: 670b7305663d7673a8c00a7abc9c49e792db1ab2810a29adb25fe29bcb6b53c4
---

# [CustomEditor](CustomEditor.md).isFallback

## Declaration

```csharp
public bool isFallback;
```

### Description

If true, match this editor only if all non-fallback editors do not match. Defaults to false.

Unity does a two-pass match to hook up editors with inspected types. First the non-fallback editors are tested, and if none match, then the fallbacks are tested for a match. Setting this flag lets you set up a default editor for a given type, while still permitting another editor type to override it.
