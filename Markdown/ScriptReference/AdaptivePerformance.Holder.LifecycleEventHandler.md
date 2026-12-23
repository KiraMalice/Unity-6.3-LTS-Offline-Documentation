---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Holder.LifecycleEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Holder.LifecycleEventHandler.html"
source_sha256: b0f7fe387dd47cd959fe48484748f85fe5ea318cdba203bd0fe67e71715424a6
---

# [Holder](AdaptivePerformance.Holder.md).LifecycleEventHandler

## Declaration

```csharp

```

### Description

Occurs when the Adaptive Performance instance is created or destroyed during lifecycle changes.

This event fires automatically when the [Holder.Instance](AdaptivePerformance.Holder.Instance.md) property value changes. A [LifecycleChangeType.Created](AdaptivePerformance.LifecycleChangeType.Created.md) event
fires when a new [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md) instance is assigned, and a [LifecycleChangeType.Destroyed](AdaptivePerformance.LifecycleChangeType.Destroyed.md) event fires
when the instance is set to null.  
  
 Subscribe to this event to track when Adaptive Performance becomes available or unavailable. Doing so
is useful for managing dependent systems or UI state that relies on Adaptive Performance.  
  
 The event fires from the [Holder.Instance](AdaptivePerformance.Holder.Instance.md) property setter, so it occurs during [Holder.Initialize](AdaptivePerformance.Holder.Initialize.md) and
[Holder.Deinitialize](AdaptivePerformance.Holder.Deinitialize.md) operations.

```csharp
 using UnityEngine;
 using UnityEngine.AdaptivePerformance;
 
 public class AdaptivePerformanceTracker : MonoBehaviour
 {
     void Start()
     {
         // Subscribe to lifecycle events.
         Holder.LifecycleEventHandler += OnAdaptivePerformanceLifecycle;
     }
 
     void OnDestroy()
     {
         // Unsubscribe to prevent memory leaks.
         Holder.LifecycleEventHandler -= OnAdaptivePerformanceLifecycle;
     }
 
     void OnAdaptivePerformanceLifecycle(IAdaptivePerformance instance, LifecycleChangeType changeType)
     {
         switch (changeType)
         {
             case LifecycleChangeType.Created:
                 Debug.Log("Adaptive Performance is now available.");
                 break;
             case LifecycleChangeType.Destroyed:
                 Debug.Log("Adaptive Performance is no longer available.");
                 break;
         }
     }
 }
```
