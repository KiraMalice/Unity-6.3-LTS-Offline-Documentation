---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Types.DebugSymbolLevel.GradleDefault.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Types.DebugSymbolLevel.GradleDefault.html"
source_sha256: 6697f90c3ddaea91a3df83fec27f2ca85f3e68fee806639481c77382786b48c4
---

**Method group is Obsolete**

#

### Description

Unity does not include native debug metadata in the application build. Gradle packages the debug meta data during the build process.

Additionally, the `debugSymbolLevel` entry is not included in the `build.gradle` file. Select this enum value when you don't require a symbol package, such as when native debugging isn't needed or when you don't need to upload symbol files to the Play Store. This option results in slightly faster builds.
