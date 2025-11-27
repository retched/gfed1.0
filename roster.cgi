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
@tkeys = keys(%roster);

@keys = sort {
 if($roster{$a}[$c_name] lt $roster{$b}[$c_name]){
  return -1;
 }
 return 1;
} @tkeys;

$size = @keys + 1;

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

printheader('');
print <<EOF;
 <TABLE width="80%" BGCOLOR="$table" BORDER="0" CELLPADDING="5">
 <TR>
   <TD VALIGN="top" WIDTH="20%" ALIGN="left" ROWSPAN="$size">
EOF
printmenu();

print <<EOF;
    </FONT>
   </TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Name</B></FONT></TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Move</B></FONT></TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Style</B></FONT></TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Title</B></FONT></TD>
 </TR>
EOF

foreach $key (@keys){
  if($key ne 'admin'){
   if($roster{$key}[$c_title] eq ''){
     $roster{$key}[$c_title] = "&nbsp;";
   }
  print <<EOF;
<TR>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$roster{$key}[$c_name]</FONT></TD>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$roster{$key}[$c_move]</FONT></TD>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$types[$roster{$key}[$c_style]]</FONT></TD>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$roster{$key}[$c_title]</FONT></TD>
</TR>
EOF
  }
}

print <<EOF;
<TR HEIGHT=100%>
  <TD COLSPAN=4><p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;</TD>
</TR>
 </TABLE>
</BODY>
</HTML>
EOF


  

