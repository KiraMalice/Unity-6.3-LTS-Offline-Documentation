---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/plug-ins-native-invoke.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/plug-ins-native-invoke.html"
source_sha256: 5980025ba88bd9ec77f040beb5df94ece1404e7cdbe0a2b5446fa427d7c0012d
---

# Call functions

Native plug-in interoperation works in both directions: managed C# code can call unmanaged functions in a native plug-in, and unmanaged code can call back into managed functions through a function pointer.

| **Topic** | **Description** |
| --- | --- |
| **[Call unmanaged functions from managed code](plug-ins-native-invoke-unmanaged.md)** | Declare and call an unmanaged function in a native plug-in from your C# scripts. |
| **[Call managed functions from unmanaged code](plug-ins-native-invoke-managed.md)** | Pass a C# delegate to native code so that unmanaged functions can call back into your managed code. |

## Additional resources

- [Consuming Unmanaged DLL Functions](https://learn.microsoft.com/en-us/dotnet/framework/interop/consuming-unmanaged-dll-functions)
