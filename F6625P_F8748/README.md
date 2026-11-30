# F6625P

## Configuration Decryption and Re-Encryption
When you export `config.bin` from the web interface you can use [ZTE Config Utility](https://github.com/mkst/zte-config-utility) to decrypt it.
<br>Here's an example of the decryption command:
```sh
python zte-config-utility/examples/encode.py F6625P_decrypted.xml --mac 38:91:48:82:45:C2 --serial ZTEGD6EE5675 --little-endian --signature 'F6625P' --include-header
```
You can find the MAC address and GPON SN on the label on the router.
<br>Once you run the command it will print something like this
```
Successfully decrypted and decompressed config.bin using (key, iv): ('D6EE5675c24582489138', 'ZTE%FN$GponNJ025')
```
<br>Keep the key for the encryption.
<br>The most interesting part is
```xml
</Tbl>
<Tbl name="DevAuthInfo" RowCount="6">
<Row No="0">
<DM name="ViewName" val="IGD.AU1" defval="IGD.AU1"/>
<DM name="Alias" val="" defval=""/>
<DM name="Enable" val="1" defval="1"/>
<DM name="AppID" val="1" defval="1"/>
<DM name="User" val="admin" defval="admin"/>
<DM name="Pass" val="5tkCEhZE9TzG" defval="5tkCEhZE9TzG"/>
<DM name="Level" val="1" defval="1"/>
<DM name="ChgPwd" val="0" defval="0"/>
<DM name="Keyword" val="" defval=""/>
<DM name="PassSeed" val="" defval=""/>
<DM name="Extra" val="" defval=""/>
<DM name="ExtraInt" val="0" defval="0"/>
</Row>
```
Once you find the `admin` user's password you can use it to login on the web interface.
<br>To re-encrypt the file after making changes you can run the following command with the key you got from the decryption command
```sh
python zte-config-utility/examples/encode.py config.xml --key 'D6EE5675c24582489138' --iv 'ZTE%FN$GponNJ025' --signature 'F6625P' --payload-type 6 --include-header --little-endian
```
