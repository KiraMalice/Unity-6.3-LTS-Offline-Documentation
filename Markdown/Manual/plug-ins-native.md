---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/plug-ins-native.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/plug-ins-native.html"
source_sha256: 3c41db4b92daad93166f5e9408cb6787c9686f8fb5fa41d284cd7ac500e5c609
---

# Native plug-ins

Unity supports native plug-ins, which are libraries of unmanaged code written in languages such as C, C++, and Objective-C. Native plug-ins let the managed C# code you write call functions from these libraries, so you can integrate middleware libraries and reuse existing C and C++ code. You can use both precompiled libraries and source code files as native plug-ins.

Unity also provides native APIs that let your plug-ins interact directly with Unity engine systems such as rendering, profiling, and logging, without going through managed code. For more information, refer to [Native plug-in APIs](native-plugin-interface.md). For platform-specific information on native plug-ins, refer to the relevant section under [Platform development](PlatformSpecific.md).

| **Topic** | **Description** |
| --- | --- |
| **[Introduction to native plug-ins in Unity](plug-ins-native-overview.md)** | Understand how native plug-ins work in Unity, which forms you can import them in, and how managed code interoperates with them. |
| **[Call functions](plug-ins-native-invoke.md)** | Call unmanaged functions in a native plug-in from C#, and call back into managed code from unmanaged code. |
| **[Import unmanaged functions as C# methods](plug-ins-native-dllimport.md)** | Use the `DllImport` attribute to tell the scripting runtime which native library contains an unmanaged function. |
| **[Pass data between managed and unmanaged code](plug-ins-native-pass-data.md)** | Exchange primitives, structures, arrays, and strings between managed C# code and unmanaged native code. |

For platform-specific information on native plug-ins, refer to the relevant section under [Platform development](PlatformSpecific.md).

## Additional resources

- [Low-level native plug-in interface](native-plugin-interface.md)
- [Platform development](PlatformSpecific.md)
- [DllImportAttribute](https://learn.microsoft.com/en-us/dotnet/api/system.runtime.interopservices.dllimportattribute?view=net-7.0)
- [Mono Interop with native libraries](https://www.mono-project.com/docs/advanced/pinvoke/)
- [Consuming Unmanaged DLL Functions](https://learn.microsoft.com/en-us/dotnet/framework/interop/consuming-unmanaged-dll-functions)
- [Marshalling Data with Platform Invoke](https://learn.microsoft.com/en-us/dotnet/framework/interop/marshalling-data-with-platform-invoke)
