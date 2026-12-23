---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.RegisterRenderPipelineSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.RegisterRenderPipelineSettings.html"
source_sha256: d14382bf6e88e96ba470c271eda364309206e2c19386a9f4e5c22f3fe96030a7
---

**Method group is Obsolete**

# [GraphicsSettings](Rendering.GraphicsSettings.md).RegisterRenderPipelineSettings

## Declaration

```csharp
Obsolete 


public static void RegisterRenderPipelineSettings(Rendering.RenderPipelineGlobalSettings settings);
```

## Declaration

```csharp
Obsolete 


public static void RegisterRenderPipelineSettings(Type renderPipelineType,
Rendering.RenderPipelineGlobalSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset to register for a given [RenderPipeline](Rendering.RenderPipeline.md). The method does nothing if the parameter is null. |
| renderPipelineType | The type of [RenderPipeline](Rendering.RenderPipeline.md). |

### Description

Register a [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) instance for a given [RenderPipeline](Rendering.RenderPipeline.md). A [RenderPipeline](Rendering.RenderPipeline.md) can have only one registered [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) instance.

When registering a [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset for a given [RenderPipeline](Rendering.RenderPipeline.md), if there is already a registered [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset for that [RenderPipeline](Rendering.RenderPipeline.md), the new one replaces it.
The method does nothing if the settings parameter is null.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleRenderPipelineAsset : RenderPipelineAsset
{
    protected override RenderPipeline CreatePipeline()
    {
        return new ExampleRenderPipeline();
    }
}

public class ExampleRenderPipeline : RenderPipeline
{
    public ExampleRenderPipeline()
    {
        var mySettings = ExampleRPGlobalSettings.Create();
        ExampleRPGlobalSettings.RegisterToGraphicsSettings(mySettings);
    }

    protected override void Render(ScriptableRenderContext renderContext, Camera[] cameras)
    {
        // Do something
    }

    public virtual RenderPipelineGlobalSettings globalSettings
    {
        get { return ExampleRPGlobalSettings.instance; }
    }

    protected virtual void Dispose(bool disposing)
    {
        ExampleRPGlobalSettings.UnregisterToGraphicsSettings();
    }
}

public class ExampleRPGlobalSettings : RenderPipelineGlobalSettings
{
    private static ExampleRPGlobalSettings cachedInstance = null;
    public static ExampleRPGlobalSettings instance
    {
        get
        {
            if (cachedInstance == null)
                cachedInstance = GraphicsSettings.GetSettingsForRenderPipeline<ExampleRenderPipeline>() as ExampleRPGlobalSettings;
            return cachedInstance;
        }
    }

    public static void RegisterToGraphicsSettings(ExampleRPGlobalSettings newSettings)
    {
        GraphicsSettings.RegisterRenderPipelineSettings<ExampleRenderPipeline>(newSettings as RenderPipelineGlobalSettings);
        cachedInstance = null;
    }

    public static void UnregisterToGraphicsSettings()
    {
        GraphicsSettings.UnregisterRenderPipelineSettings<ExampleRenderPipeline>();
        cachedInstance = null;
    }

    static public ExampleRPGlobalSettings Create()
    {
        ExampleRPGlobalSettings assetCreated = ScriptableObject.CreateInstance<ExampleRPGlobalSettings>();
        return assetCreated;
    }
}
```
