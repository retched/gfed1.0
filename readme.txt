Setting Up GFED 1.0

One of the first lines in each file is something like:

push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");

You should change the:

D:/inetpub/hosted/geeksoft.com/fed/

To the path of the files on your webserver. Once you've
completed this open the file titled gfed.pl

$image_path = "D:/inetpub/hosted/geeksoft.com/fed/images/";
$file_path = "D:/inetpub/hosted/geeksoft.com/fed/files/";
$script_path = "http://www.geeksoft.net/fed";
$domain = "geeksoft.net";

You may also need to change the path to Perl from

#!/usr/bin/perl

to the path where perl is located on your server, possibly:

#!/usr/local/bin/perl

Change each of these variables to the paths of the appropriate directory.

Upload all of the files to your CGI enabled webserver. Check the permissions.

you should be ready to go!!  Have FUN!!



