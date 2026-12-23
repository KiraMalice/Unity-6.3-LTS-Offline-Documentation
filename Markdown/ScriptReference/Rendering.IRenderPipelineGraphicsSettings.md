---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IRenderPipelineGraphicsSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IRenderPipelineGraphicsSettings.html"
source_sha256: 325dc4882fdcf44ad868e24c5c16592597b1798a7b81f93cd5023a514c6dbccb
---

# IRenderPipelineGraphicsSettings

interface in
UnityEngine.Rendering

## Declaration

```csharp

```

### Description

Classes implementing this interface are stored in [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md). Use them to store project default data.

```csharp
using System;
using System.ComponentModel;
using UnityEngine;
using UnityEngine.Rendering;

[
    Serializable,               // required
    Categorization.CategoryInfo("Dummy",1), Categorization.ElementInfo("A",10), // optional: sort out in the Graphics tab
    SupportedOnRenderPipeline   // optional: which SRP support it
]
public class DummyA : IRenderPipelineGraphicsSettings
{
    enum Version
    {
        Initial,

        Count,
        Last = Count - 1
    }
    [SerializeField] Version m_Version = Version.Last;
    int IRenderPipelineGraphicsSettings.version => (int)m_Version;
    bool IRenderPipelineGraphicsSettings.isAvailableInPlayerBuild => false;

    // data project wise
    public int myInt = 33;
}
```

### Properties

| Property | Description |
| --- | --- |
| [isAvailableInPlayerBuild](Rendering.IRenderPipelineGraphicsSettings-isAvailableInPlayerBuild.md) | If the setting is available in player build. |
| [version](Rendering.IRenderPipelineGraphicsSettings-version.md) | The current version of this settings. |

### Public Methods

| Method | Description |
| --- | --- |
| [Reset](Rendering.IRenderPipelineGraphicsSettings.Reset.md) | Optional method to perform custom reset logic. |
