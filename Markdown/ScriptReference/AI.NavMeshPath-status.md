---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshPath-status.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshPath-status.html"
source_sha256: 8b6856935af50e49718978dbe19b11c1c025f921d34fb3c8170490d77639ed97
---

# [NavMeshPath](AI.NavMeshPath.md).status

## Declaration

```csharp
public AI.NavMeshPathStatus status;
```

### Description

Status of the path. (Read Only)

This reports whether the path reaches the target, reaches part of the way to the target, or is just not valid. Among other reasons, a path returns [NavMeshPathStatus.PathInvalid](AI.NavMeshPathStatus.PathInvalid.md) if it can't determine the nearest polygon of the source or target position, or if the path would have been a partial result, but the point closest to the target on the final polygon could not be determined. These situations are rare, and may arise if the navigation mesh is being changed while a path is being calculated.
