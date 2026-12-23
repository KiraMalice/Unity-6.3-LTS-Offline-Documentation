---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.DependencyType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.DependencyType.html"
source_sha256: f4e1f540d847ca0da415abe08c25b3b566dc2bbc826b9f2f74a1df8ffb2b2abf
---

# DependencyType

enumeration

## Declaration

```csharp

```

### Description

Dependency calculation flags to control what is returned, and how it operates.

### Properties

| Property | Description |
| --- | --- |
| [RecursiveOperation](Build.Content.DependencyType.RecursiveOperation.md) | Depencency calculation is recursive. For each new valid reference discovered during calculation, the dependencies of those references will also be included in the returned results. |
| [MissingReferences](Build.Content.DependencyType.MissingReferences.md) | Object dependencies returned for only missing references. |
| [ValidReferences](Build.Content.DependencyType.ValidReferences.md) | Depencency calculation is not recursive. Only dependencies of the initial passed in set will be returned. |
| [DefaultDependencies](Build.Content.DependencyType.DefaultDependencies.md) | Default mode. Dependencies are calculated recursively, and only valid references are returned. |
