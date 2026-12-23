---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.SceneViewState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.SceneViewState.html"
source_sha256: d74169f9004883e16ba56f9a3294f35e0bd7053b5a1459d3e02fd44058fce91a
---

# SceneViewState

class in
UnityEditor

## Declaration

```csharp

```

### Description

A collection of graphic settings for this [SceneView](SceneView.md). All graphic settings are boolean.

After changing settings, call [SceneView.RepaintAll](SceneView.RepaintAll.md) to redraw the scene with the new values.

### Properties

| Property | Description |
| --- | --- |
| [allEnabled](SceneView.SceneViewState-allEnabled.md) | Whether all graphic settings are enabled for this SceneViewState. |
| [alwaysRefresh](SceneView.SceneViewState-alwaysRefresh.md) | Whether to redraw SceneView at a fixed interval. |
| [alwaysRefreshEnabled](SceneView.SceneViewState-alwaysRefreshEnabled.md) | Whether to redraw SceneView at a fixed interval. |
| [cloudsEnabled](SceneView.SceneViewState-cloudsEnabled.md) | Whether the clouds are rendered in this SceneView. |
| [flaresEnabled](SceneView.SceneViewState-flaresEnabled.md) | Whether lens flares render in this SceneView. |
| [fogEnabled](SceneView.SceneViewState-fogEnabled.md) | Whether fog renders in this SceneView. |
| [fxEnabled](SceneView.SceneViewState-fxEnabled.md) | Whether to render (when enabled) effects in this SceneView. |
| [imageEffectsEnabled](SceneView.SceneViewState-imageEffectsEnabled.md) | Whether image effects (post processing) render in this SceneView. |
| [particleSystemsEnabled](SceneView.SceneViewState-particleSystemsEnabled.md) | Whether particle systems render in this SceneView. |
| [showClouds](SceneView.SceneViewState-showClouds.md) | Whether the clouds are rendered in this SceneView. |
| [showFlares](SceneView.SceneViewState-showFlares.md) | Whether lens flare rendering is enabled in this SceneView. |
| [showFog](SceneView.SceneViewState-showFog.md) | Whether fog rendering is enabled in this SceneView. |
| [showImageEffects](SceneView.SceneViewState-showImageEffects.md) | Whether image effects (post processing) rendering is enabled in this SceneView. |
| [showParticleSystems](SceneView.SceneViewState-showParticleSystems.md) | Whether particle systems rendering is enabled in this SceneView. |
| [showSkybox](SceneView.SceneViewState-showSkybox.md) | Whether the skybox rendering is enabled in this SceneView. |
| [showVisualEffectGraphs](SceneView.SceneViewState-showVisualEffectGraphs.md) | Whether visual effect graphs rendering is enabled in this SceneView. |
| [skyboxEnabled](SceneView.SceneViewState-skyboxEnabled.md) | Whether the skybox renders in this SceneView. |
| [visualEffectGraphsEnabled](SceneView.SceneViewState-visualEffectGraphsEnabled.md) | Whether visual effect graphs render in this SceneView. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SceneView.SceneViewState](SceneView.SceneViewState-ctor.md) | Creates a new SceneViewState with either default values or values from another SceneViewState. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetAllEnabled](SceneView.SceneViewState.SetAllEnabled.md) | Sets all graphic settings, for this SceneViewState, to either true or false. |
