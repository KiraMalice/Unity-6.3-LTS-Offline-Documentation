---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/asset-store-upm-validate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/asset-store-upm-validate.html"
source_sha256: 0438b452e8c9f07bfc89526481bacdb55cea4933d95dfb181ecd5098ece86ed5
---

# Validate and upload a UPM package for the Asset Store

**Note**: Paid UPM packages are not yet available on the Publisher Portal. You can publish free UPM packages.

To validate a UPM package for the Asset Store, perform the following steps.

## Prerequisites

- [Set up a product draft in the Publisher Portal with a reserved package technical name](asset-store-upm-create-draft.md).
- Follow the instructions in [Package development workflow](CustomPackages.md) to create a UPM package. Your package must follow the same naming convention that you set in the draft package, for example `com.company.product.tools`. UPM packages have a size limitation of 550 MB.

## Validate and upload to the Editor

1. Install [Asset Store Publishing Tools](https://assetstore.unity.com/packages/package/5368745).
2. Open the Unity Editor and go to **Window** > **Tools** > **Asset Store** > **Validator**.
3. Select **UPM** as the **Validation Type** and run the Validator.
4. After you’ve fixed any issues the Validator highlights, open the **Asset Store Uploader** (**Window** > **Tools** > **Asset Store** > **Uploader**).
5. Select the **UPM Packages** tab, and then select **Upload** on the package you want to upload to the Asset Store.

Once the upload is successful, a link to the Publisher Portal is available, where you can continue to configure product listing. In the Product Portal you can fill in the package’s metadata details, product details, media, and submit the product for approval. For more information, refer to [Submit an UPM package for approval to the Asset Store](asset-store-upm-submit.md).

## Additional resources

- [Asset Store UPM Publishing Tools](https://assetstore.unity.com/packages/package/5368745)
- [Submit an UPM package for approval to the Asset Store](asset-store-upm-submit.md)
- [Check the status of a UPM package for the Asset Store](asset-store-upm-check-status.md)
