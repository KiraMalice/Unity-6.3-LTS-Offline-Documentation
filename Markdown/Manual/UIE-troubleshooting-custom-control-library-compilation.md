---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/UIE-troubleshooting-custom-control-library-compilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/UIE-troubleshooting-custom-control-library-compilation.html"
source_sha256: f68c3e9d30b55120208d24be18769d441952c5666fd3c837ea03e2f4119eb07f
---

# Troubleshooting custom control library compilation

This troubleshooting guide helps you resolve issues when compiling custom controls into DLLs.

## Symptoms

When you compile custom controls into DLLs, you might encounter the following issues:

- Custom controls don’t appear in the UI Builder.
- Custom controls don’t serialize correctly when building libraries (DLLs).

## Cause

UI Toolkit uses the [UxmlElement](../ScriptReference/UIElements.UxmlElementAttribute.md) code generator to support UXML serialization. However, when compiling custom controls into DLLs, the generated serialization code isn’t included by default, causing issues with element visibility and serialization.

## Resolution

To resolve this issue, run the UI Toolkit source generator (`Unity.UIToolkit.SourceGenerator.dll`) during the DLL compilation process.

1. Find the source generator file in your Unity installation. It’s typically located at: `<Unity Installation Path>\Data\Tools\Unity.SourceGenerators\Unity.UIToolkit.SourceGenerator.dll`.
2. Add the source generator as an analyzer in your library project’s `.csproj` file within an `<ItemGroup>`:

   ```
   <ItemGroup>
       <Analyzer Include="path\to\Unity.UIToolkit.SourceGenerator.dll" />
   </ItemGroup>
   ```
3. Compile your library as usual. This triggers the source generator, which generates the required [UxmlSerializedData](../ScriptReference/UIElements.UxmlSerializedData.md) class for your custom control.

**Tip**: Always rebuild your library against the Unity version you’re using because the generated code might vary between versions.

## Additional resources

- [Customize the custom control UXML tag name](ui-systems/custom-control-customize-uxml-tag-names.md)
- [Define UXML attributes for built-in data types](ui-systems/custom-control-attributes-built-in-types.md)
- [Define UXML attributes for complex data types](ui-systems/custom-control-attributes-complex-data-types.md)
- [Customize UXML attributes](ui-systems/custom-control-customize-uxml-attributes.md)
