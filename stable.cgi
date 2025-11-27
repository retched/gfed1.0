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

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if(exists($roster{$login}) == 0){
  error("<b>$login</b> is not a valid login");
  exit;
}

if($roster{$login}[$c_pass] eq encrypt($pass)){
  $stable = $cgi->param('stable');
  $roster{$login}[$c_stable] = $stable;
  saveleague($leagueid);
  printpage($login,"Your stable has been changed to $stable");  
  exit;
}else{
  error("Invalid Password for <b>$login</b>");
  exit;
}
