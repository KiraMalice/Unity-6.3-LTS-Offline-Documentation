---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Resource.AddOnDemandResourceTags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Resource.AddOnDemandResourceTags.html"
source_sha256: ad089891e8bea189fe5959900b2bdc05416a2bdfed361c27db77947c8f6c2760
---

# [Resource](iOS.Resource.md).AddOnDemandResourceTags

## Declaration

```csharp
public iOS.Resource AddOnDemandResourceTags(params string[] newTags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newTags | On-demand resource tag strings to assign to this resource. |

### Returns

**Resource**
The resulting [Resource](iOS.Resource.md) instance after the operation.

### Description

Assigns one or more on-demand resource tags to this resource and returns the same instance for method chaining. Duplicate tags are ignored.

Tags classify a resource for on-demand delivery. The iOS system uses them to download resources from the App Store after initial installation. Enable **On Demand Resources** in **Player Settings** > **iOS** > **On Demand Resources** for tags to have any effect at runtime.
