---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes-needsRetetrahedralization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes-needsRetetrahedralization.html"
source_sha256: 175d2046898f8d7072e05f400de1c8e93a87a5679635f3b93a72ac2b62f962f8
---

# [LightProbes](LightProbes.md).needsRetetrahedralization

## Declaration

```csharp

```

### Description

An event which is called when the number of currently loaded light probes changes due to additive scene loading or unloading.

For GameObjects rendered using light probe data, Unity uses a tetrahedral space mapping to calculate which light probes to use when rendering each GameObject based on the object's position.  
  
When new light probe data is added or existing light probe data is removed, the tetrahedral space mapping between the light probe positions needs to be re-calculated to account for the new light probes which have been additively loaded in, or for the removed probes which belonged to a scene that was unloaded.  
  
This `needsRetetrahedralization` event is triggered when you either additively load or unload Scenes which contain light probe data, allowing you to decide when you should make the call to [LightProbes.Tetrahedralize](LightProbes.Tetrahedralize.md) or [LightProbes.TetrahedralizeAsync](LightProbes.TetrahedralizeAsync.md) to retetrahedralize the light probe data.  
  
Because light probe data is considered to be external data that is referenced in the scene, but is not part of the scene itself, it is asynchronously loaded and can sometimes load in after the scene load/unload operation appears to have completed.  
  
Therefore if you are loading or unloading scenes which contain light probe data, you should use this event to determine when to retetrahedralize, rather than relying on the [SceneManager.sceneLoaded](SceneManagement.SceneManager-sceneLoaded.md) event, because when the sceneLoaded event is called, the new light probe data may not yet be up-to-date.  
  
In addition, if you are loading multiple scenes which each contain additional light probe data, you should wait for the corresponding number of `needsRetetrahedralization` events before retetrahedralizing the light probe data, because recalculating it after each event would be time-consuming and unnecessary. For example, if you were to additively load five scenes which each contain light probe data, you should wait for all five needsRetetrahedralization events before calling [LightProbes.Tetrahedralize](LightProbes.Tetrahedralize.md) or [LightProbes.TetrahedralizeAsync](LightProbes.TetrahedralizeAsync.md).
