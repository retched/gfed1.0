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
 if($roster{$a}[$c_stable] lt $roster{$b}[$c_stable]){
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
   <TD>
 <FONT FACE="verdana, arial" Size="2" Color="white">
EOF

$laststable="~";
foreach $key (@keys){
 if($key ne 'admin'){
  if($roster{$key}[$c_stable] eq $laststable){
    print "<li> $roster{$key}[$c_name]\n";
  }else{
    if($roster{$key}[$c_stable] ne ""){
      $laststable = $roster{$key}[$c_stable];
      print "</ul>\n";
      print "<b>$laststable</b>\n";
      print "<ul>\n";
      print "<li> $roster{$key}[$c_name]\n";
    }
  }
 }
}

print <<EOF;
</ul>
</TD>
 </TR>
EOF

print <<EOF;
<TR HEIGHT=100%>
  <TD><p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;</TD>
</TR>
 </TABLE>
</BODY>
</HTML>
EOF


  

