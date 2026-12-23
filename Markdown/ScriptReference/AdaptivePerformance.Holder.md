---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Holder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Holder.html"
source_sha256: 37bddea97d4029b2e92589e8d650e22e6504738eb83d5b498e8b35a6dc6a7c40
---

# Holder

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Global access to the default Adaptive Performance interface and lifecycle management controls.

The `Holder` class provides a singleton pattern for accessing Adaptive Performance functionality.
Use this class to manually control the Adaptive Performance lifecycle. You can also use it to access
the main interface when **Initialize Adaptive Performance on Startup** is disabled in the Adaptive Performance settings.  
  
 The [Holder.Instance](AdaptivePerformance.Holder.Instance.md) property becomes available after successful initialization and remains
available until deinitialization completes.  
  
   
  
The following example shows how to manually initialize Adaptive Performance and access thermal status.

```csharp
 using UnityEngine;
 using UnityEngine.AdaptivePerformance;

 public class AdaptivePerformanceExample : MonoBehaviour
 {
     void Start()
     {
         // Initialize Adaptive Performance manually if Adaptive Performance isn't already initialized.
         if (Holder.Instance == null)
         {
             Holder.Initialize();
         }
         
         // Access thermal status after initialization.
         IAdaptivePerformance adaptivePerformance = Holder.Instance;
         if (adaptivePerformance != null && adaptivePerformance.Initialized)
         {
             IThermalStatus thermalStatus = adaptivePerformance.ThermalStatus;
             // The TemperatureLevel is located inside the ThermalMetrics struct.
             float currentTemperature = thermalStatus.ThermalMetrics.TemperatureLevel;
             Debug.Log($"Temperature level: {currentTemperature}");
         }
     }
 }
```

### Static Properties

| Property | Description |
| --- | --- |
| [Instance](AdaptivePerformance.Holder.Instance.md) | The default Adaptive Performance interface instance for accessing all Adaptive Performance functionality. |

### Static Methods

| Method | Description |
| --- | --- |
| [Deinitialize](AdaptivePerformance.Holder.Deinitialize.md) | Stops Adaptive Performance and cleans up all associated resources and objects. |
| [Initialize](AdaptivePerformance.Holder.Initialize.md) | Initializes Adaptive Performance and makes the instance available for use. |

### Events

| Event | Description |
| --- | --- |
| [LifecycleEventHandler](AdaptivePerformance.Holder.LifecycleEventHandler.md) | Occurs when the Adaptive Performance instance is created or destroyed during lifecycle changes. |
