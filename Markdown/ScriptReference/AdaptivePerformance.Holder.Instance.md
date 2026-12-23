---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Holder.Instance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Holder.Instance.html"
source_sha256: 237ba6587f2b2ccdf22d34971b9d2b5bade861879cb17851be8312a18b62829a
---

# [Holder](AdaptivePerformance.Holder.md).Instance

## Declaration

```csharp
public static AdaptivePerformance.IAdaptivePerformance Instance;
```

### Description

The default Adaptive Performance interface instance for accessing all Adaptive Performance functionality.

This property becomes available after calling Initialize and successful initialization.
The instance remains available until Deinitialize is called.  
  
 Check that this property isn't null and that [IAdaptivePerformance.Initialized](AdaptivePerformance.IAdaptivePerformance.Initialized.md)
is true before using Adaptive Performance features.  
  
 Setting this property triggers [LifecycleEventHandler](AdaptivePerformance.LifecycleEventHandler.md) events when the value changes.
