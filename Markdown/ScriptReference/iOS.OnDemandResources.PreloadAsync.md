---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.OnDemandResources.PreloadAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.OnDemandResources.PreloadAsync.html"
source_sha256: 952eec18fbcfa3caa55158d150129f5aaa8eaa569a55902b96e94120d9faf087
---

# [OnDemandResources](iOS.OnDemandResources.md).PreloadAsync

## Declaration

```csharp
public static iOS.OnDemandResourcesRequest PreloadAsync(string[] tags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tags | Tags for On Demand Resources that should be included in the request. |

### Returns

**OnDemandResourcesRequest**
Object representing ODR request.

### Description

Creates an On Demand Resources (ODR) request.

The request will include all resources indicated by the given tags. If operation completes successfuly, then the request object will keep those resources alive until [OnDemandResourcesRequest.Dispose](iOS.OnDemandResourcesRequest.Dispose.md) is called or the request gets collected by a garbage collector.  
  
Additional resources: [OnDemandResourcesRequest](iOS.OnDemandResourcesRequest.md).
