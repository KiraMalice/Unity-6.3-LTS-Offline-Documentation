---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.html"
source_sha256: 65143934835bc235c52e075008a539e57d22aadba4fa97ae93fe217e87dd2525
---

# GraphicsDevice

class in
UnityEngine.AMD

/

Implemented in:[UnityEngine.AMDModule](UnityEngine.AMDModule.md)

## Declaration

```csharp

```

### Description

Provides the main entry point for the AMD Module. Use this to interact with the FSR2 feature.

The `GraphicsDevice` includes an interface for creating and managing feature contexts, handling FSR2 command execution, and providing utility methods for quality mode resolution management.  
  
`GraphicsDevice` is needed to implement FSR2 outside of the built-in integration to the [HDRP Dynamic Resolution](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/Dynamic-Resolution.html).  
  
Before using `GraphicsDevice`, ensure the [AMDUnityPlugin](AMD.AMDUnityPlugin.md) is loaded and the device is initialized via [GraphicsDevice.CreateGraphicsDevice](AMD.GraphicsDevice.CreateGraphicsDevice.md).  
  
Additional resources: [AMDUnityPlugin](AMD.AMDUnityPlugin.md), [FSR2Context](AMD.FSR2Context.md), [FSR2TextureTable](AMD.FSR2TextureTable.md), [FSR2CommandInitializationData](AMD.FSR2CommandInitializationData.md), [FSR2CommandExecutionData](AMD.FSR2CommandExecutionData.md)

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.HighDefinition;
using UnityEngine.AMD;

// Example HDRP custom pass 
public class CustomFSRPass : CustomPass
{
    public static bool EnsureAMDPluginLoaded()
    {
        if (!AMDUnityPlugin.IsLoaded())
        {
            Debug.Log("AMDUnityPlugin is not loaded!");
            if (!AMDUnityPlugin.Load())
            {
                Debug.LogError("Unable to load AMDUnityPlugin");
                return false;
            }
        }
        Debug.Log("AMDUnityPlugin is successfully loaded!");
        return true;
    }

    void InitializeAMDDevice()
    {
        if (!EnsureAMDPluginLoaded())
            return;

        // AMDUnityPlugin initialization will handle device creation for us.
        // In case the device is not created, we call the static method GraphicsDevice.CreateGraphicsDevice().
        amdDevice = GraphicsDevice.device == null ? GraphicsDevice.CreateGraphicsDevice() : GraphicsDevice.device;

        Debug.LogFormat("AMD.GraphicsDevice initialized w/ version {0}", GraphicsDevice.version);
    }

    protected override void Setup(ScriptableRenderContext renderContext, CommandBuffer cmd)
    {
        if (amdDevice == null)
        {
            InitializeAMDDevice();
        }
        
        float scalingRatio = fsr2Context == null ? 1.0f : amdDevice.GetUpscaleRatioFromQualityMode(m_Quality);
        fsr2OutputColorBuffer = RTHandles.Alloc(
            new Vector2(scalingRatio, scalingRatio),
            dimension: TextureDimension.Tex2D,
            colorFormat: GraphicsFormat.R16G16B16A16_SFloat,
            name: "fsr2OutputColorBuffer",
            enableRandomWrite: true
        );

        // other pass setup code
    }

    protected override void Execute(CustomPassContext ctx)
    {
        bool initializeFsr2Context = fsr2Context == null || HasInputResolutionChanged(ctx) || HasOutputResolutionChanged(ctx);
        if (initializeFsr2Context)
        {
            if (fsr2Context != null)
            {
                amdDevice.DestroyFeature(ctx.cmd, fsr2Context);
                fsr2Context = null;
            }

            FSR2CommandInitializationData initData = new FSR2CommandInitializationData();
            // populate initData
            fsr2Context = amdDevice.CreateFeature(ctx.cmd, initData);
        }

        fsr2Context.executeData.enableSharpening = m_EnableSharpening ? 1 : 0;
        // populate rest of fsr2Context.executeData 
        
        FSR2TextureTable fsr2TextureTable = new FSR2TextureTable()
        {
            // populate texture table
        };

        amdDevice.ExecuteFSR2(ctx.cmd, fsr2Context, fsr2TextureTable);
    }

    protected override void Cleanup()
    {
        // pass cleanup code

        // No explicit clean up is necessary for AMD.GraphicsDevice, all handled internally
    }

    private GraphicsDevice amdDevice = null;
    private FSR2Context fsr2Context = null;
    private RTHandle fsr2OutputColorBuffer;
    // other member variables
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [device](AMD.GraphicsDevice-device.md) | Gets the device created by GraphicsDevice.CreateGraphicsDevice. If the device hasn't been created this property evaluates to null. |
| [version](AMD.GraphicsDevice-version.md) | Gets the version that corresponds to the Unity host plugin that manages the AMD.AMDUnityPlugin official library. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateFeature](AMD.GraphicsDevice.CreateFeature.md) | Creates an FSR2Context object. |
| [DestroyFeature](AMD.GraphicsDevice.DestroyFeature.md) | Destroys a specific FSR2Context created with GraphicsDevice.CreateFeature. |
| [ExecuteFSR2](AMD.GraphicsDevice.ExecuteFSR2.md) | Records the execution of the FSR2 pass into a rendering command buffer. This call does not execute the command buffer, it only appends custom commands into it. |
| [GetRenderResolutionFromQualityMode](AMD.GraphicsDevice.GetRenderResolutionFromQualityMode.md) | Queries the resolution configuration from a specified quality mode preset. |
| [GetUpscaleRatioFromQualityMode](AMD.GraphicsDevice.GetUpscaleRatioFromQualityMode.md) | Gets a precomputed upscaling ratio based on a preset quality setting. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateGraphicsDevice](AMD.GraphicsDevice.CreateGraphicsDevice.md) | Creates the main API object. Call this method only once in your application. |
