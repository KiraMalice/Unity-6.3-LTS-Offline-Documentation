---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.OnDemandResourcesRequest.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.OnDemandResourcesRequest.Dispose.html"
source_sha256: 5f3693c8404f143e041e54589be380ae26dbbdb81cb5469a7b30e6ef3030429b
---

# [OnDemandResourcesRequest](iOS.OnDemandResourcesRequest.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Release all resources kept alive by On Demand Resources (ODR) request.

[OnDemandResourcesRequest](iOS.OnDemandResourcesRequest.md) will keep the on demand resource alive until either [Dispose](iOS.OnDemandResourcesRequest.Dispose.md) is called or the request object is collected by the garbage collector, which is the equivalent of calling [NSBundleResourceRequest.endAccessingResources](https://developer.apple.com/library/ios/documentation/Foundation/Reference/NSBundleResourceRequest_Class/) class.
