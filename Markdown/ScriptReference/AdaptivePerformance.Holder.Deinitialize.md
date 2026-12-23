---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Holder.Deinitialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Holder.Deinitialize.html"
source_sha256: e137363f8989fa0cd02431372e2e6774c9e6de1107efff45052996c076e83287
---

# [Holder](AdaptivePerformance.Holder.md).Deinitialize

## Declaration

```csharp
public static void Deinitialize();
```

### Description

Stops Adaptive Performance and cleans up all associated resources and objects.

Use this method to perform a complete shutdown of the Adaptive Performance system. This method first stops
any running Adaptive Performance operations by calling [IAdaptivePerformance.DeinitializeAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.DeinitializeAdaptivePerformance.md).
It then cleans up the provider infrastructure and sets [Holder.Instance](AdaptivePerformance.Holder.Instance.md) to null.  
  
 After this method completes successfully, all
Adaptive Performance functionality is unavailable until Initialize is called again.  
  
 It's safe to call this method even if Adaptive Performance isn't currently initialized.

```csharp
 using UnityEngine;
 using UnityEngine.AdaptivePerformance;

 public class AdaptivePerformanceManager : MonoBehaviour
 {
     void OnApplicationPause(bool pauseStatus)
     {
         if (pauseStatus)
         {
             // Adaptive Performance state before deinitialization.
             Debug.Log($"Adaptive Performance initialized: {Holder.Instance.Initialized}");

             // Clean up Adaptive Performance when app is paused.
             Holder.Deinitialize();
             Debug.Log("Adaptive Performance deinitialized");

             // Adaptive Performance state after deinitialization.
             Debug.Log($"Adaptive Performance initialized: {Holder.Instance!=null && Holder.Instance.Initialized}");
         }
     }
 }
```
