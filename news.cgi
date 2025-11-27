#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;
 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

@keys = sort(keys(%roster));
my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

printheader('');
print <<EOF;
 <TABLE BGCOLOR="$table" WIDTH="80%" CELLPADDING="3" BORDER="0">
 <TR>
   <TD VALIGN="top" ALIGN="left">
EOF
printmenu();

print <<EOF;
    </FONT>
   </TD>
   <TD WIDTH="80%" VALIGN="top">
   <FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
EOF
$roster{'admin'}[$l_news] =~ s/\|/\r\n/g;
print $roster{'admin'}[$l_news];

print <<EOF;
   </FONT>
  </TD>
 </TR>
 </TABLE>
</BODY>
</HTML>
EOF
