---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.OnDemandResourcesRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.OnDemandResourcesRequest.html"
source_sha256: f51fab1b2403b40b740cc21d1bc43341590c8d8c90a2a96feb12d2f81fa21b38
---

# OnDemandResourcesRequest

class in
UnityEngine.iOS

/

Inherits from:[AsyncOperation](AsyncOperation.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a request for On Demand Resources (ODR). It's an [AsyncOperation](AsyncOperation.md) and can be yielded in a coroutine.

**NOTE:** only available on iOS.  
  
Creating an [OnDemandResourcesRequest](iOS.OnDemandResourcesRequest.md) is equivalent to calling  [NSBundleResourceRequest.beginAccessingResourcesWithCompletionHandler](https://developer.apple.com/reference/foundation/nsbundleresourcerequest/1614840-beginaccessingresources) . The request will keep the on demand resource alive until either [Dispose](iOS.OnDemandResourcesRequest.Dispose.md)() is called or the request object is collected by a garbage collector, which is the equivalent of calling [NSBundleResourceRequest.endAccessingResources](https://developer.apple.com/reference/foundation/nsbundleresourcerequest/1614843-endaccessingresources) .

```csharp
using UnityEngine;
using UnityEngine.iOS;
using System;
using System.Collections;

public static class Loader
{
    public static IEnumerator LoadAsset(string resourceName)
    {
        // Create the request
        var request = OnDemandResources.PreloadAsync(new string[] { "Asset's ODR tag" });

        // Wait until request is completed
        yield return request;

        // Check for errors
        if (request.error != null)
            throw new Exception("ODR request failed: " + request.error);

        // Get path to the resource and use it
        var path = request.GetResourcePath(resourceName);
        Debug.Log(path);

        // Call Dispose() when resource is no longer needed.
        request.Dispose();
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [error](iOS.OnDemandResourcesRequest-error.md) | Returns an error after operation is complete. |
| [loadingPriority](iOS.OnDemandResourcesRequest-loadingPriority.md) | Sets the priority for request. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](iOS.OnDemandResourcesRequest.Dispose.md) | Release all resources kept alive by On Demand Resources (ODR) request. |
| [GetResourcePath](iOS.OnDemandResourcesRequest.GetResourcePath.md) | Gets file system's path to the resource available in On Demand Resources (ODR) request. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [allowSceneActivation](AsyncOperation-allowSceneActivation.md) | Allows a scene to be activated as soon as it's ready. |
| [isDone](AsyncOperation-isDone.md) | When the value is true, then the operation has finished. Otherwise, the operation is in progress. (Read Only) |
| [priority](AsyncOperation-priority.md) | Integer representing the execution order priority of this AsyncOperation. |
| [progress](AsyncOperation-progress.md) | A floating point value representing the operation's current state of progress toward completion, where 1.0 represents completion. (Read Only) |

### Events

| Event | Description |
| --- | --- |
| [completed](AsyncOperation-completed.md) | Raised when this AsyncOperation operation has completed. |
