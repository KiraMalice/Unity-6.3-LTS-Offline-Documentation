---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/plug-ins-native-pass-data.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/plug-ins-native-pass-data.html"
source_sha256: 5d0be453ef69558bdc36743840232a8ac5a0543bd84d55619b6693f0455e3f2b
---

# Pass data between managed and unmanaged code

When you call functions across the boundary between managed C# code and unmanaged native code, both sides must agree on the memory layout of the data and how long it stays in memory. How you pass data depends on its type: primitive values, structs and unions, NativeArrays, and strings each need different handling.

| **Topic** | **Description** |
| --- | --- |
| [**Pass data between managed and unmanaged code introduction**](plug-ins-native-pass-data-introduction.md) | Understand how the stack, the managed heap, and marshalling affect data you pass to native code, and when to pin data in memory. |
| [**Match primitive types between C# and native code**](plug-ins-native-pass-primitives.md) | Declare matching C# and C types so primitive values pass without data corruption. |
| [**Structures, classes, and unions**](plug-ins-native-pass-types.md) | How to pass complex types. |
| [**NativeArrays**](plug-ins-native-pass-nativearrays.md) | How to pass NativeArray objects. |
| [**Pass strings between C# and native code**](plug-ins-native-pass-strings.md) | How to pass string objects. |

## Additional resources

- [Call unmanaged functions from managed code](plug-ins-native-invoke-unmanaged.md)
- [Call managed functions from unmanaged code](plug-ins-native-invoke-managed.md)
- [Introduction to native plug-ins in Unity](plug-ins-native-overview.md)
- [Managed memory](performance-managed-memory.md)
