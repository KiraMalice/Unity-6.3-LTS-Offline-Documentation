---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildMarkup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildMarkup.html"
source_sha256: 5ce5e4637b026cbed413cb784e5302a043b90284539b331ccd68388669987a51
---

# NavMeshBuildMarkup

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

The NavMesh build markup allows you to control how certain objects are treated during the NavMesh build process, specifically when collecting sources for building.

You can override the area type or specify that certain objects should be excluded from collected sources. The markup can be applied hierarchically or to only the specified object. Additional resources: [NavMeshBuilder.CollectSources](AI.NavMeshBuilder.CollectSources.md).

### Properties

| Property | Description |
| --- | --- |
| [applyToChildren](AI.NavMeshBuildMarkup-applyToChildren.md) | Use this to specify if the GameObject's children also use these markup settings. |
| [area](AI.NavMeshBuildMarkup-area.md) | The area type to use when override area is enabled. |
| [generateLinks](AI.NavMeshBuildMarkup-generateLinks.md) | Use this to specify whether the GameObject and its children should be included in the link generation process. |
| [ignoreFromBuild](AI.NavMeshBuildMarkup-ignoreFromBuild.md) | Use this to specify whether the GameObject and its children should be ignored. |
| [overrideArea](AI.NavMeshBuildMarkup-overrideArea.md) | Use this to specify whether the area type of the GameObject and its children should be overridden by the area type specified in this struct. |
| [overrideGenerateLinks](AI.NavMeshBuildMarkup-overrideGenerateLinks.md) | Use this to specify whether the default links generation condition for the GameObject and its children should be overridden by the generateLinks option specified in this struct. |
| [overrideIgnore](AI.NavMeshBuildMarkup-overrideIgnore.md) | Set this to true in order to enable the ignoreFromBuild property. |
| [root](AI.NavMeshBuildMarkup-root.md) | Use this to specify which GameObject (including the GameObject’s children) the markup should be applied to. |
