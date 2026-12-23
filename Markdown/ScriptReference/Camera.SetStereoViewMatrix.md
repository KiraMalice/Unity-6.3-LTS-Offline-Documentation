---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.SetStereoViewMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.SetStereoViewMatrix.html"
source_sha256: e2e7937522b2a7ab9831312e923f262d5f231a7b4307ef315ac26f7f1f90a1d1
---

# [Camera](Camera.md).SetStereoViewMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void SetStereoViewMatrix(Camera.StereoscopicEye eye,
Matrix4x4 matrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Specifies the stereoscopic view matrix to set. |
| matrix | The matrix to be set. |

### Description

Sets a custom view matrix for a specific stereoscopic eye.

In general, you should use the view matrices provided by the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) for accurate stereoscopic rendering. However, when needed for specific scenarios, you can override the view matrices to achieve specific effects. For example, you would need to set custom projection and view matrices to implement binoculars in VR.  
  
 When you set custom view matrices, the Camera analyzes them to determine whether it is safe to use a single cull pass or if it must separately cull each eye. Use [Camera.areVRStereoViewMatricesWithinSingleCullTolerance](Camera-areVRStereoViewMatricesWithinSingleCullTolerance.md) to find out which will be used.  
  
 Call [Camera.ResetStereoViewMatrices](Camera.ResetStereoViewMatrices.md) to revert the camera back to using the view matrices provided by the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md). Note that the [Camera.stereoSeparation](Camera-stereoSeparation.md) is not applied until you call [Camera.ResetStereoViewMatrices](Camera.ResetStereoViewMatrices.md).  
  
 Additional resources: [Camera.ResetStereoViewMatrices](Camera.ResetStereoViewMatrices.md), [Camera.stereoSeparation](Camera-stereoSeparation.md), [Camera.areVRStereoViewMatricesWithinSingleCullTolerance](Camera-areVRStereoViewMatricesWithinSingleCullTolerance.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
    }

    // Update is called once per frame
    void Update()
    {
        Camera cam = GetComponent<Camera>();

        Matrix4x4 viewL = cam.worldToCameraMatrix;
        Matrix4x4 viewR = cam.worldToCameraMatrix;

        viewL[12] += 0.011f;
        viewR[12] -= 0.011f;
        cam.SetStereoViewMatrix(Camera.StereoscopicEye.Left, viewL);
        cam.SetStereoViewMatrix(Camera.StereoscopicEye.Right, viewR);
    }
}
```
