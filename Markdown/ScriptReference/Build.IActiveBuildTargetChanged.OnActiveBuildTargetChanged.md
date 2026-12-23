---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IActiveBuildTargetChanged.OnActiveBuildTargetChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IActiveBuildTargetChanged.OnActiveBuildTargetChanged.html"
source_sha256: 79f7be6bfb125b861e31453a1d89da3e2d7843189ed27ab0edd7526b07a13b7f
---

# [IActiveBuildTargetChanged](Build.IActiveBuildTargetChanged.md).OnActiveBuildTargetChanged

## Declaration

```csharp
public void OnActiveBuildTargetChanged(BuildTarget previousTarget,
BuildTarget newTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| previousTarget | The build target before the change. |
| newTarget | The new active build target. |

### Description

This function is called automatically when the active build platform has changed.

Additional resources: [SwitchActiveBuildTarget](EditorUserBuildSettings.SwitchActiveBuildTarget.md).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ActiveBuildTargetListener : IActiveBuildTargetChanged
{
    public int callbackOrder { get { return 0; } }
    public void OnActiveBuildTargetChanged(BuildTarget previousTarget, BuildTarget newTarget)
    {
        Debug.Log("Switched build target to " + newTarget);
    }
}
```
