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

@keys = sort{
my($wins1,$wins2,$len1,$len2,$loss1,$loss2,$mat1,$mat2);
$wins1 = $roster{$a}[$c_wins]+1;
$loss1 = $roster{$a}[$c_losses]+1;
$mat1 = $wins1+$loss1;

$wins2 = $roster{$b}[$c_wins]+1;
$loss2 = $roster{$b}[$c_losses]+1;
$mat2 = $wins2+$loss2;

$t1 = $wins1/($loss1)*$mat1;
$t2 = $wins2/($loss2)*$mat2;

return $t2 <=> $t1;

} keys(%roster);
$size = @keys + 1;

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

printheader('');
print <<EOF;
 <TABLE BGCOLOR="$table" WIDTH="80%" CELLPADDING="3" BORDER="0">
 <TR>
   <TD VALIGN="top" ALIGN="left" WIDTH="20%" ROWSPAN="$size">
EOF
printmenu();

print <<EOF;
    </FONT>
   </TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Num</B></FONT></TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Name</B></FONT></TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Wins</B></FONT></TD>
   <TD><FONT FACE="verdana, arial" SIZE="2" COLOR="$font"><B>Losses</B></FONT></TD>
 </TR>
EOF

$x = 0;
foreach $key (@keys){
  if($key ne 'admin'){
  $x++;
  print <<EOF;
<TR>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$x</FONT></TD>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$roster{$key}[$c_name]</FONT></TD>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$roster{$key}[$c_wins]</FONT></TD>
  <TD><FONT FACE="verdana, arial" SIZE="1" COLOR="$font">$roster{$key}[$c_losses]</FONT></TD>
</TR>
EOF
  }
}

print <<EOF;
  <TR HEIGHT=100%>
    <TD COLSPAN=4><p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;<p>&nbsp;</TD>
  </TR>
  </TABLE>
</BODY>
</HTML>
EOF


  

