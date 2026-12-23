---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GlobalArtifactDependencyVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GlobalArtifactDependencyVersion.html"
source_sha256: 83fcf49f7c59947d769eee389fd453248e38bb0bf85857ce8a581e2a13a7b75f
---

# [AssetDatabase](AssetDatabase.md).GlobalArtifactDependencyVersion

## Declaration

```csharp
public static uint GlobalArtifactDependencyVersion;
```

### Description

Changes during Refresh if anything has changed that can invalidate any artifact.

If this version doesn't change then all artifacts are still valid that were requested during this version.
