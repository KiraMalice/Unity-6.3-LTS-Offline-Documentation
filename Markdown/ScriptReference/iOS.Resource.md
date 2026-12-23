---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Resource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Resource.html"
source_sha256: cccea64c23b262f68847895c553ed355334ab5df1d4c43911ea1e9d5042c360e
---

# Resource

class in
UnityEditor.iOS

## Declaration

```csharp

```

### Description

Represents a file resource to include in the iOS Xcode asset catalog, with optional on-demand resource tags and device-specific variants.

A `Resource` maps a named entry in the Xcode asset catalog to one or more source files on disk. Use the two-parameter constructor when the resource has a single source file. Use the one-parameter constructor together with [Resource.BindVariant](iOS.Resource.BindVariant.md) when you need different files for different device configurations. Use [Resource.AddOnDemandResourceTags](iOS.Resource.AddOnDemandResourceTags.md) to mark the resource for on-demand delivery. All methods return the same instance, so calls can be chained.  
  
Additional resources: [BuildPipeline](iOS.BuildPipeline.md), iOS.iOSDeviceRequirement.

### Constructors

| Constructor | Description |
| --- | --- |
| [Resource](iOS.Resource-ctor.md) | Creates a file resource with the specified name, without a source file path. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddOnDemandResourceTags](iOS.Resource.AddOnDemandResourceTags.md) | Assigns one or more on-demand resource tags to this resource and returns the same instance for method chaining. Duplicate tags are ignored. |
| [BindVariant](iOS.Resource.BindVariant.md) | Adds a file variant selected by device requirements and returns the same instance for method chaining. |
