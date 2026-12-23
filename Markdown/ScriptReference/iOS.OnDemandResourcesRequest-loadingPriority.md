---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.OnDemandResourcesRequest-loadingPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.OnDemandResourcesRequest-loadingPriority.html"
source_sha256: 5f2356f44179c21328aaece5c6ad98e5d67c0c7c0da611006768de93b9e3d945
---

# [OnDemandResourcesRequest](iOS.OnDemandResourcesRequest.md).loadingPriority

## Declaration

```csharp
public float loadingPriority;
```

### Description

Sets the priority for request.

Value range is [0; 1] or greater than 1 to give the request special "urgent" status.  
  
Equivalent to setting [NSBundleResourceRequest.loadingPriority](https://developer.apple.com/library/ios/documentation/Foundation/Reference/NSBundleResourceRequest_Class/).
