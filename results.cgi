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

@keys = sort {($roster{$b}[$c_wins]+1) <=> ($roster{$a}[$c_wins]+1)} keys(%roster);
$size = @keys + 1;

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

open(FILE,$file_path.$leagueid.".card") or error("Couldn't open $file_path$leagueid.card"),exit;

printheader("Latest Results");
print <<EOF;
 <TABLE WIDTH="80%" BGCOLOR="$table">
 <TR>
   <TD VALIGN="top" ALIGN="left" ROWSPAN="$size">
   <FONT FACE="verdana, arial" SIZE="2" COLOR="$font">
EOF
if(($cgi->cookie('login') ne '' or $login) and ($cgi->cookie('pass') ne '' or $pass)){
 print "<center><b>[</b><a href=$script_path/login.cgi?$leagueid+login>User Page</a><b>]</b></center><p>\n";
}

while(<FILE>){
  print $_;
}

close(FILE);
print <<EOF;
   </FONT>
   </TD>
 </TR>
 </TABLE>
</CENTER>
</BODY>
</HTML>
EOF

