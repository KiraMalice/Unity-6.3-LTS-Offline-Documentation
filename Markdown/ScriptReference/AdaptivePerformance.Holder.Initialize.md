---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Holder.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Holder.Initialize.html"
source_sha256: e6eb9ebbd66b15af9262e0997064e599b442d3ec111960bc26b83e35f074500b
---

# [Holder](AdaptivePerformance.Holder.md).Initialize

## Declaration

```csharp
public static void Initialize();
```

### Description

Initializes Adaptive Performance and makes the instance available for use.

Only use this method when **Initialize Adaptive Performance on Startup** is disabled in Adaptive Performance settings.  
  
 This method initializes the Adaptive Performance provider infrastructure and then completes initialization on the resulting instance by calling
[IAdaptivePerformance.InitializeAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.InitializeAdaptivePerformance.md).  
  
 If the instance is already available, this method returns immediately without performing any operations.
After successful initialization, the [Holder.Instance](AdaptivePerformance.Holder.Instance.md) property becomes available and you can use it to access
Adaptive Performance functionality.

```csharp
 using UnityEngine;
 using UnityEngine.AdaptivePerformance;

 public class AdaptivePerformanceManager : MonoBehaviour
 {
     void Start()
     {
         // Check if manual initialization is needed.
         if (Holder.Instance == null)
         {
             Holder.Initialize();
             // Verify initialization succeeded.
             if (Holder.Instance != null && Holder.Instance.Initialized)
             {
                 Debug.Log("Adaptive Performance initialized successfully.");
             }
         }
     }
 }
```
