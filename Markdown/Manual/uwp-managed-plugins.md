---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/uwp-managed-plugins.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/uwp-managed-plugins.html"
source_sha256: 51d1d9bc9bad7f2bf1a9310ba9ee3b2da960863f0054e195b6b2c3e25fa80b98
---

# Use managed UWP plug-ins

Managed plug-ins are managed .NET assemblies that are managed outside of Unity and compiled into dynamically-linked libraries (DLLs). For information about how to create and use managed plug-ins, refer to [Managed plug-ins](plug-ins-managed.md).

The IL2CPP scripting backend exposes the same .NET API surface as the Unity Editor and standalone Player. As a result, you can use the same plug-ins and you don’t have to compile separate versions to target different .NET APIs for Universal Windows Platform (UWP).

## Additional resources

- [Managed plug-ins](plug-ins-managed.md)
- [Import and configure plug-ins](plug-in-inspector.md)
- [Microsoft documentation on Managed code](https://learn.microsoft.com/en-us/dotnet/standard/managed-code)
